# gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel
- **Objects:** 350
- **Updated:** 2026-12-02 11:02:36

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview_bottom_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 103, 
  "attribute_names": [
    "ActualPrice", 
    "BOX_TYPE", 
    "BigWorld", 
    "CameraRelatedEvents", 
    "CollectorVehicleConsts", 
    "Currency", 
    "DIALOG_BUTTON_ID", 
    "DefaultVehPreviewDataProvider", 
    "DialogsInterface", 
    "ExchangeCreditsWebProductMeta", 
    "GameSeasonType", 
    "HasCtxEvent", 
    "I18nConfirmDialogMeta", 
    "IAppLoader", 
    "IExternalLinksController", 
    "IGoodiesCache", 
    "IHeroTankController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ILootBoxSystemController", 
    "IMarathonEventsController", 
    "IRestoreController", 
    "ITEM_PRICE_EMPTY", 
    "ITradeInController", 
    "IVehicleComparisonBasket", 
    "IWalletController", 
    "ItemPackEntry", 
    "ItemPackTypeGroup", 
    "ItemPrice", 
    "MENU", 
    "MONEY_UNDEFINED", 
    "Money", 
    "OFFER_CHANGED_EVENT", 
    "ObtainingMethodInfo", 
    "ObtainingMethods", 
    "R", 
    "RES_ICONS", 
    "RentType", 
    "ShopBundleVehiclePreviewMetricsLogger", 
    "SoftException", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "URLMacros", 
    "VEHICLE_PREVIEW", 
    "VIEW_ALIAS", 
    "VehiclePreviewBottomPanel", 
    "VehiclePreviewBottomPanelMeta", 
    "_ButtonState", 
    "_CouponData", 
    "_buildBuyButtonTooltip", 
    "_buildRestoreButtonTooltip", 
    "_getCollectibleWarningStr", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "canBuyGoldForVehicleThroughWeb", 
    "chooseItemPriceVO", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "factory", 
    "findFirst", 
    "formatPrice", 
    "g_clientUpdateManager", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "g_techTreeDP", 
    "getActionPriceData", 
    "getActiveOffer", 
    "getHeroTankPreviewParams", 
    "getItemPackObtainingInfo", 
    "getItemPricesVO", 
    "getItemUnlockPricesVO", 
    "getPriceTypeAndValue", 
    "icons", 
    "int2roman", 
    "logging", 
    "lookupItem", 
    "makeTooltip", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "namedtuple", 
    "showBuyGoldForBundle", 
    "showBuyProductOverlay", 
    "showGetVehiclePage", 
    "showItemTooltip", 
    "showLootBoxBuyWindow", 
    "showLootBoxEntry", 
    "showVehicleRentDialog", 
    "text_styles", 
    "time", 
    "time_formatters", 
    "time_utils", 
    "vehicle_collector_helper"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ActualPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BUY_PRICE", 
    "RENT_PRICE", 
    "RESTORE_PRICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackTypeGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.OFFER_CHANGED_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offerChanged

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ObtainingMethodInfo(confirmation_key, btn_label)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "btn_label", 
    "confirmation_key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ObtainingMethodInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ObtainingMethodInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo.btn_label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo.confirmation_key

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.R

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_uniqueItemCode", 
    "logBundlePurchased", 
    "logOpenPurchaseConfirmation", 
    "logPurchaseConfirmationClosed", 
    "onViewClosed", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewMetricsLogger"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger.logBundlePurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger.logOpenPurchaseConfirmation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger.logPurchaseConfirmationClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger.onViewClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 143, 
  "attribute_names": [
    "BUYINGPANEL_ALERTLABEL", 
    "BUYINGPANEL_AVAILABLEFORWOTPLUS", 
    "BUYINGPANEL_BUYBTN_LABEL_BUY", 
    "BUYINGPANEL_BUYBTN_LABEL_BUYITEMPACK", 
    "BUYINGPANEL_BUYBTN_LABEL_EXCHANGE", 
    "BUYINGPANEL_BUYBTN_LABEL_FORCOINSOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_FREEOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OFFSPRING", 
    "BUYINGPANEL_BUYBTN_LABEL_RENT", 
    "BUYINGPANEL_BUYBTN_LABEL_RESEARCH", 
    "BUYINGPANEL_BUYBTN_LABEL_RESTORE", 
    "BUYINGPANEL_BUYBTN_LABEL_TOBOXES", 
    "BUYINGPANEL_COLLECTIBLE_NOTRESEARCHEDVEHICLESWARNING", 
    "BUYINGPANEL_COMPENSATION", 
    "BUYINGPANEL_COMPENSATION_BODY", 
    "BUYINGPANEL_CUSTOMOFFER_BUY", 
    "BUYINGPANEL_CUSTOMOFFER_RESEARCH", 
    "BUYINGPANEL_FROMBOXES_FULLLABEL", 
    "BUYINGPANEL_FROMBOXES_HIGHLIGHTENLABEL", 
    "BUYINGPANEL_FROMBOXES_LABEL", 
    "BUYINGPANEL_FRONTLINEPACK_COUPONLABEL", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_ACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE_ADD_DISCOUNT", 
    "BUYINGPANEL_LABEL", 
    "BUYINGPANEL_NOTRESEARCHEDVEHICLEWARNING", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_CREDITS", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_GOLD", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_BODY", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_CYCLESLEFT", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_TIMELEFT", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_LABEL_ENUM", 
    "BUYINGPANEL_OFFER_RENT_LABEL_SEASON", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_NAME_ENUM", 
    "BUYINGPANEL_OFFER_RENT_NAME_SEASON", 
    "BUYINGPANEL_OFFER_RENT_TITLE_FRONTLINE_ORDINAL", 
    "BUYINGPANEL_PERSONALTRADEIN_TITLE", 
    "BUYINGPANEL_PRESENT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_CURRENTLEVEL", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_REWIND_ENABLE_TEXT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_TEXT", 
    "BUYINGPANEL_STYLE_BUTTON_BUY", 
    "BUYINGPANEL_STYLE_CAPTION_USERMONEY", 
    "BUYINGPANEL_STYLE_DESCRIPTION_MAXLEVEL", 
    "BUYINGPANEL_STYLE_DESCRIPTION_NONPROGRESSION", 
    "BUYINGPANEL_STYLE_DESCRIPTION_WAITING", 
    "BUYINGPANEL_STYLE_STATUS_1", 
    "BUYINGPANEL_STYLE_STATUS_2", 
    "BUYINGPANEL_TRADEINLABEL", 
    "BUYINGPANEL_TRADEIN_EXPIRED", 
    "BUYINGPANEL_TRADEIN_FOOTERNOTE", 
    "BUYINGPANEL_TRADEIN_INVALIDTRADEOFFVEHICLE", 
    "BUYINGPANEL_TRADEIN_NOTAVAILABLETRADEOFFVEHICLES", 
    "BUYINGPANEL_TRADEIN_PERSONALTRADEOFFPRICETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICEFREETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICETEXT", 
    "BUYINGPANEL_UNIQUEVEHICLELABEL", 
    "DISCLAIMER", 
    "DISCLAIMER_BUTTON", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERS", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERSMAINREWARD", 
    "HEADER_BACKBTN_DESCRLABEL_BLUEPRINTSEXCHANGE", 
    "HEADER_BACKBTN_DESCRLABEL_CLANSUPPLY", 
    "HEADER_BACKBTN_DESCRLABEL_COLLECTIONS", 
    "HEADER_BACKBTN_DESCRLABEL_ENUM", 
    "HEADER_BACKBTN_DESCRLABEL_EVENTPROGRESSION", 
    "HEADER_BACKBTN_DESCRLABEL_FRONTLINE", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON_POST", 
    "HEADER_BACKBTN_DESCRLABEL_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_PERSONALAWARDS", 
    "HEADER_BACKBTN_DESCRLABEL_RANKED", 
    "HEADER_BACKBTN_DESCRLABEL_REFERRALPROGRAM", 
    "HEADER_BACKBTN_DESCRLABEL_RESEARCHTREE", 
    "HEADER_BACKBTN_DESCRLABEL_RESOURCEWELL", 
    "HEADER_BACKBTN_DESCRLABEL_SHOP", 
    "HEADER_BACKBTN_DESCRLABEL_SKILLTREEPRESTIGE", 
    "HEADER_BACKBTN_DESCRLABEL_STORAGE", 
    "HEADER_BACKBTN_DESCRLABEL_VEHICLECOMPARE", 
    "HEADER_BACKBTN_LABEL", 
    "HEADER_CLOSEBTN_LABEL", 
    "HEADER_TITLE", 
    "HERO_HEADER_TITLE", 
    "INFOPANEL_COLLECTIBLE_DESC", 
    "INFOPANEL_COLLECTIBLE_TITLE", 
    "INFOPANEL_LEVEL", 
    "INFOPANEL_PREMIUM_BONSTEXT", 
    "INFOPANEL_PREMIUM_BONSTITLE", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTEXT", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTITLE", 
    "INFOPANEL_PREMIUM_CREDITSMULTIPLIER", 
    "INFOPANEL_PREMIUM_CREDITSTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTITLE", 
    "INFOPANEL_PREMIUM_FREEEXPMULTIPLIER", 
    "INFOPANEL_PREMIUM_FREEEXPTEXT", 
    "INFOPANEL_PREMIUM_NOCREWTRANSFERPENALTYTEXT", 
    "INFOPANEL_PREMIUM_RESERVETEXT", 
    "INFOPANEL_PREMIUM_RESERVETITLE", 
    "INFOPANEL_TAB_BROWSE_NAME", 
    "INFOPANEL_TAB_CREWINFO_LOCKTITLE", 
    "INFOPANEL_TAB_CREWINFO_NAME", 
    "INFOPANEL_TAB_ELITEFACTSHEET_INFO", 
    "INFOPANEL_TAB_ELITEFACTSHEET_TITLE", 
    "INFOPANEL_TAB_FACTSHEET_NAME", 
    "INFOPANEL_TAB_LISTDESC_CREW", 
    "INFOPANEL_TAB_LISTDESC_CREWEQUIPS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLSEQUIPS", 
    "INFOPANEL_TAB_MODULES_NAME", 
    "INFOPANEL_TAB_MODULES_UNLOCKABLEMODULES", 
    "MODULESPANEL_LABEL", 
    "MODULESPANEL_NOMODULESOPTIONS", 
    "MODULESPANEL_STATUS_TEXT", 
    "MODULESPANEL_TITLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_LABEL_BUY", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_NOTENOUGHFUNDS", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_SERVICEUNAVAILABLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_UNAVAILABLE", 
    "SHOWCASESTYLEBUYING_BOUGHTMSG", 
    "SHOWCASESTYLEBUYING_NOVEHICLEMSG", 
    "SHOWCASESTYLEBUYING_OUTOFTIMEMSG", 
    "SHOWCASESTYLEBUYING_TIMEREMAINING_DESC", 
    "TOPPANEL_TAB_BASEVEHICLE_VEHICLE", 
    "TOPPANEL_TAB_PERSONALNUMBERVEHICLE_STYLE", 
    "TOPPANEL_TAB_STYLE", 
    "TOPPANEL_TAB_VEHICLE", 
    "getBackBtnLabel", 
    "getOfferLabel", 
    "getOfferName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW.getBackBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW.getOfferLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "as_setBuyDataS", 
    "as_setCouponS", 
    "as_setOffersDataS", 
    "as_setSetItemsDataS", 
    "as_setSetTitleTooltipS", 
    "as_setSetVehiclesDataS", 
    "as_updateLeftTimeS", 
    "onBuyOrResearchClick", 
    "onCarouselVehicleSelected", 
    "onCouponSelected", 
    "onOfferSelected", 
    "showTooltip", 
    "updateData"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_setBuyDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_setCouponS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_setOffersDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_setSetItemsDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_setSetTitleTooltipS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_setSetVehiclesDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_updateLeftTimeS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.onBuyOrResearchClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.onCarouselVehicleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.onCouponSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.onOfferSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.showTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, useCompactData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ButtonState(enabled, itemPrice, label, icon, iconAlign, isAction, actionTooltip, tooltip, title, isMoneyEnough, isUnlock, isPrevItemsUnlock, customOffer, isShowSpecial, isHeroTankFromBoxes)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "actionTooltip", 
    "customOffer", 
    "enabled", 
    "icon", 
    "iconAlign", 
    "isAction", 
    "isHeroTankFromBoxes", 
    "isMoneyEnough", 
    "isPrevItemsUnlock", 
    "isShowSpecial", 
    "isUnlock", 
    "itemPrice", 
    "label", 
    "title", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ButtonState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ButtonState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.actionTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.customOffer

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 12

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.icon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.iconAlign

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.isAction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.isHeroTankFromBoxes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 14

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.isMoneyEnough

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.isPrevItemsUnlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.isShowSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 13

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.isUnlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.itemPrice

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.title

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._getCollectibleWarningStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mainString, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._logger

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.canBuyGoldForVehicleThroughWeb

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.getActiveOffer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (offers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.getHeroTankPreviewParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.getItemUnlockPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*unlockProps)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.showBuyProductOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (params=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.showLootBoxBuyWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.showLootBoxEntry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.showVehicleRentDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCD, rentType, nums, seasonType, price, buyParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo.btn_label (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethodInfo.confirmation_key (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.onBuyOrResearchClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_setBuyDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_setSetVehiclesDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.showTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.onCouponSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_setCouponS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_setSetItemsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.onCarouselVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_setSetTitleTooltipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.onOfferSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_updateLeftTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelMeta.as_setOffersDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ActualPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW.getBackBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW.getOfferLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VEHICLE_PREVIEW.getOfferName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController.status (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController.isAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IWalletController.isSyncing (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.isPrevItemsUnlock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.customOffer (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.isMoneyEnough (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.actionTooltip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.iconAlign (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.isHeroTankFromBoxes (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.isShowSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.title (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.enabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.tooltip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.label (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.itemPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.isUnlock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._ButtonState.isAction (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackTypeGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> gui.shared.utils.vehicle_collector_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger - **INHERITS** -> uilogging.shop.base_loggers.ShopPreviewMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger.logOpenPurchaseConfirmation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger.logPurchaseConfirmationClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger.onViewClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger.onViewOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ShopBundleVehiclePreviewMetricsLogger.logBundlePurchased (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.CollectorVehicleConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.HasCtxEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ExchangeCreditsWebProductMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ExchangeCreditsWebProductMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ExchangeCreditsWebProductMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ExchangeCreditsWebProductMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ExchangeCreditsWebProductMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ExchangeCreditsWebProductMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ExchangeCreditsWebProductMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ExchangeCreditsWebProductMeta._getItemIconType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry.description (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry.extra (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry.id (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry.count (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry.title (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry.iconSource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry.compensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPackEntry.groupID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider.packCouponData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__packCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider.getBuyType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider.getBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider.getOffersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getCustomOfferData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider.getItemPackBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider.separateItemsPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider.getItemsPackData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getCompensationData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getWarningInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DefaultVehPreviewDataProvider.getOffersBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.URLMacros.parse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.URLMacros.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.URLMacros.hasMarcos (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.URLMacros._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController.setEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController.setInteractive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.I18nConfirmDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.GameSeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._CouponData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._CouponData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._CouponData.item (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._CouponData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._CouponData.discount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._CouponData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel._CouponData.selected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelMeta.VehiclePreviewBottomPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__onSyncCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__getBtnDataLockedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__purchasePackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setMarathonEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__timeOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__research (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.onBuyOrResearchClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setIsHeroTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.showTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setTimerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__isReferralWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__buyRequestConfirmation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__getBestOfferTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__purchaseHeroTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__getOfferByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__checkBtnEnableByPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__hasExternalLink (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__isHeroTankFromBoxes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.onCarouselVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__setShortLeftTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setInfoTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setObtainingInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.onCouponSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__setDateLeftTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__onServerSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__getCurrentOfferDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setBuyParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__purchaseMarathonPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__onVehicleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.onOfferSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__getPackPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setBackCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__isStoreWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__updateBtnState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__getBtnDataUnlockedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__getUnlockedVehicleBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__setUsageLeftTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__getBtnData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__stopTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__getBtnDataCollectibleVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__getCurrentOfferTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__onRestoreChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__purchaseOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__onLeftTimeUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__purchaseSingleVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setBundlePreviewMetricsLogger (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__startTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__getConfirmationDialogKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setPackItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__getBtnDataPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__onBlueprintsModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._VehiclePreviewBottomPanel__updateEnabledState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setBackAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethods - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethods - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ObtainingMethods._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel - **IMPORTS** -> time (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.changeSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.createBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.attachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.createLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.detachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.showLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.syncCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.getApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.DIALOG_BUTTON_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IExternalLinksController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IExternalLinksController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IExternalLinksController.getURL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IExternalLinksController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IExternalLinksController.externalAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IExternalLinksController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.IExternalLinksController.open (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice.price (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice.defPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_bottom_panel.ItemPrice.isActionPrice (Runtime class dictionary)