# gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers
- **Objects:** 83
- **Updated:** 2026-12-02 11:02:10

## Objects

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "IItemsCache", 
    "ILobbyContext", 
    "_getUrl", 
    "absolute_import", 
    "addParamsToUrlQuery", 
    "dependency", 
    "getBattlePassCoinProductsUrl", 
    "getBattlePassTalerProductsUrl", 
    "getBlueprintsExchangeUrl", 
    "getBonsDevicesUrl", 
    "getBonsInstructionsUrl", 
    "getBonsUrl", 
    "getBonsVehiclesUrl", 
    "getBuyBattlePassUrl", 
    "getBuyBonBattleBoostersUrl", 
    "getBuyCollectibleVehiclesUrl", 
    "getBuyCreditsBattleBoostersUrl", 
    "getBuyEquipmentUrl", 
    "getBuyGoldUrl", 
    "getBuyMoreGoldUrl", 
    "getBuyOptionalDevicesUrl", 
    "getBuyPersonalReservesUrl", 
    "getBuyPremiumUrl", 
    "getBuyProductUrl", 
    "getBuyVehiclesUrl", 
    "getClientControlledCloseCtx", 
    "getIntegratedAuctionUrl", 
    "getPlayerSeniorityAwardsUrl", 
    "getPremiumVehiclesUrl", 
    "getRentVehicleUrl", 
    "getShopRootUrl", 
    "getShopURL", 
    "getShowcaseUrl", 
    "getSplitPageUrl", 
    "getSteelHunterProductsUrl", 
    "getTelecomRentVehicleUrl", 
    "getTradeInVehiclesUrl", 
    "getTradeOffOverlayUrl", 
    "getWotPlusPro12ShopUrl", 
    "getWotPlusPro6ShopUrl", 
    "getWotPlusShopUrl", 
    "isSubscriptionEnabled", 
    "makeBrowserParams", 
    "typing"
  ]
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.GUI_SETTINGS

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

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache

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

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext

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

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers._getUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.addParamsToUrlQuery

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBattlePassCoinProductsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBattlePassTalerProductsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBlueprintsExchangeUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBonsDevicesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBonsInstructionsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBonsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBonsVehiclesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBuyBattlePassUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBuyBonBattleBoostersUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBuyCollectibleVehiclesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBuyCreditsBattleBoostersUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBuyEquipmentUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBuyGoldUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBuyMoreGoldUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBuyOptionalDevicesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBuyPersonalReservesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBuyPremiumUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBuyProductUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getBuyVehiclesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getClientControlledCloseCtx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getIntegratedAuctionUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getPlayerSeniorityAwardsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getPremiumVehiclesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getRentVehicleUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getShopRootUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getShopURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getShowcaseUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getSplitPageUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (params)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getSteelHunterProductsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getTelecomRentVehicleUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getTradeInVehiclesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getTradeOffOverlayUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getWotPlusPro12ShopUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getWotPlusPro6ShopUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.getWotPlusShopUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.isSubscriptionEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.makeBrowserParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (waitingMessage=0, isModal=False, isHidden=False, bgAlpha=1.0, isCloseBtnVisible=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

## Relationships

- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)