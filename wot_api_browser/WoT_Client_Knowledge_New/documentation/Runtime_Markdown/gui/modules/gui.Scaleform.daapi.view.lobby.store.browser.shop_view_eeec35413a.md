# gui.Scaleform.daapi.view.lobby.store.browser.shop_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.store.browser.shop_view
- **Objects:** 90
- **Updated:** 2026-12-02 11:02:10

## Objects

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "LobbySubView", 
    "SHOP_SOUND_SPACE", 
    "ShopBase", 
    "ShopLogKeys", 
    "ShopMetricsLogger", 
    "ShopOverlay", 
    "ShopView", 
    "WebView", 
    "_ShopOverlayBase", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "getShopURL", 
    "logging"
  ]
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.LobbySubView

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

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.LobbySubView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.SHOP_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase"
  ]
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopLogKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "SHOP", 
    "SHOP_OVERLAY", 
    "SHOP_VIEW", 
    "STYLE_PREVIEW", 
    "VEHICLE_BUY_VIEW", 
    "VEHICLE_PACK_PREVIEW", 
    "VEHICLE_PACK_PURCHASE_CONFIRMATION", 
    "VEHICLE_PREVIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopLogKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopLogKeys"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_item", 
    "onViewClosed"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopMetricsLogger.onViewClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopMetricsLogger"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopOverlay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "onEscapePress"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase"
  ]
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopOverlay._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopOverlay"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopOverlay.onEscapePress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopOverlay"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ShopView__onShopResync", 
    "_dispose", 
    "itemsCache", 
    "lobbyContext", 
    "onCloseBtnClick", 
    "onEscapePress"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopBase"
  ]
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView._ShopView__onShopResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView.onCloseBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView.onEscapePress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_WebView__browserCtrl", 
    "_WebView__handleBrowserClose", 
    "_WebView__loadBrowser", 
    "_WebView__loadBrowserAS", 
    "_WebView__showBrowser", 
    "_WebView__updateSkipEscape", 
    "_dispose", 
    "_getUrl", 
    "_onError", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_refresh", 
    "getBackUrl", 
    "getBrowser", 
    "onCloseBtnClick", 
    "onEscapePress", 
    "onFocusChange", 
    "viewSize", 
    "webHandlers", 
    "webHandlersReplacements"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta"
  ]
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._WebView__handleBrowserClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._WebView__loadBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._WebView__loadBrowserAS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._WebView__showBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._WebView__updateSkipEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skipEscape)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._onError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._onUnregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.getBackUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.onCloseBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.onEscapePress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.onFocusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.viewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.webHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.webHandlersReplacements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_dispose", 
    "_onError", 
    "_populate", 
    "webHandlers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase._onError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase.webHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view._logger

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

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.shop_view.getShopURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

## Relationships

- gui.Scaleform.daapi.view.lobby.store.browser.shop_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopLogKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopLogKeys - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopLogKeys._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopOverlay - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopOverlay._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopOverlay.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase._onError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase.webHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView.onCloseBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopView._ShopView__onShopResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopMetricsLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopMetricsLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopMetricsLogger.onViewClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **INHERITS** -> gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._WebView__loadBrowserAS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._onError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._WebView__showBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.onFocusChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._getUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._WebView__updateSkipEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.webHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.getBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.onCloseBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._WebView__loadBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.getBackUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._WebView__handleBrowserClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.WebView.webHandlersReplacements (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ShopBase - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view._ShopOverlayBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)