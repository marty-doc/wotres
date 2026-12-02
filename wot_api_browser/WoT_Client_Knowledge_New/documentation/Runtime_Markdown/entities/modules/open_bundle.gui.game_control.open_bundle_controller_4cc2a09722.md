# open_bundle.gui.game_control.open_bundle_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/open_bundle.gui.game_control.open_bundle_controller
- **Objects:** 127
- **Updated:** 2026-12-02 11:22:18

## Objects

### open_bundle.gui.game_control.open_bundle_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BonusLayoutConfig", 
    "BundlesConfig", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "ILobbyContext", 
    "IOpenBundleController", 
    "ONE_DAY", 
    "OPEN_BUNDLE_GAME_PARAMS_KEY", 
    "OPEN_BUNDLE_PDATA_KEY", 
    "OpenBundleController", 
    "OpenBundleSyncData", 
    "RARE_TAG", 
    "SimpleNotifier", 
    "SwitchHangarHelper", 
    "UNIC_NOTIFICATION_TAG", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "getServerUTCTime", 
    "logging", 
    "parseBonusData", 
    "partial", 
    "serverSettingsChangeListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BonusLayoutConfig__getParameter", 
    "_BonusLayoutConfig__loadLayout", 
    "clear", 
    "getIsVisible", 
    "getPriority", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig._BonusLayoutConfig__getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parameterType, default, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig._BonusLayoutConfig__loadLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.getPriority

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.BundlesConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BundlesConfig__bundles", 
    "getBundle", 
    "getBundleIDs", 
    "getBundles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.BundlesConfig.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BundlesConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.BundlesConfig.getBundleIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BundlesConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.BundlesConfig.getBundles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BundlesConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OPEN_BUNDLE_GAME_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OPEN_BUNDLE_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

openBundle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_OpenBundleController__clear", 
    "_OpenBundleController__createConfig", 
    "_OpenBundleController__getTimeToStatusChange", 
    "_OpenBundleController__lobbyContext", 
    "_OpenBundleController__onClientUpdated", 
    "_OpenBundleController__onServerSettingsChanged", 
    "_OpenBundleController__startNotifiers", 
    "_OpenBundleController__stop", 
    "_getEvents", 
    "bundleIDs", 
    "config", 
    "fini", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "init", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "selectRandomBattle"
  ], 
  "bases": [
    "open_bundle.skeletons.open_bundle_controller.IOpenBundleController", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__createConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__getTimeToStatusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__startNotifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getTrackedByNameSections", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData.getTrackedByNameSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.RARE_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rare

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SwitchHangarHelper__hangarSpace", 
    "_SwitchHangarHelper__tryCallAction", 
    "isRandomPrbActive", 
    "onPrbEntitySwitched", 
    "selectRandomBattle", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper._SwitchHangarHelper__tryCallAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.isRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.UNIC_NOTIFICATION_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

uniqueNotification

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.parseBonusData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### open_bundle.gui.game_control.open_bundle_controller.serverSettingsChangeListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*configKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- open_bundle.gui.game_control.open_bundle_controller.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getListeners (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.EventsHandler._subscribe (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getEvents (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **INHERITS** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__clear (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__onServerSettingsChanged (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__createConfig (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__startNotifiers (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.onDisconnected (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._getEvents (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.fini (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__onClientUpdated (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__stop (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.onLobbyInited (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.init (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.onAvatarBecomePlayer (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__getTimeToStatusChange (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.SimpleNotifier - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.isRandomPrbActive (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.stop (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.onPrbEntitySwitched (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper._SwitchHangarHelper__tryCallAction (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.getPriority (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.clear (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig._BonusLayoutConfig__loadLayout (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.init (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig._BonusLayoutConfig__getParameter (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.getIsVisible (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_PROPERTY** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.update (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.clear (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_PROPERTY** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- open_bundle.gui.game_control.open_bundle_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.EventManager - **DECLARES_PROPERTY** -> open_bundle.gui.game_control.open_bundle_controller.EventManager.hasAnyListener (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.EventManager - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.EventManager.clear (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventManager - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.EventManager.register (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BundlesConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.BundlesConfig - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.BundlesConfig.getBundles (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BundlesConfig - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.BundlesConfig.getBundleIDs (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BundlesConfig - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.BundlesConfig.getBundle (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData.clear (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData.getTrackedByNameSections (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData.update (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.Event - **DECLARES_METHOD** -> open_bundle.gui.game_control.open_bundle_controller.Event.clear (Runtime class dictionary)