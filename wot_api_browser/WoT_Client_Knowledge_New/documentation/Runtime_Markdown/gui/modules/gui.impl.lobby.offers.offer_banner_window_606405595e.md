# gui.impl.lobby.offers.offer_banner_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.offers.offer_banner_window
- **Objects:** 155
- **Updated:** 2026-12-02 11:12:44

## Objects

### gui.impl.lobby.offers.offer_banner_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/offers/offer_banner_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "IAppLoader", 
    "IGuiLoader", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "OfferBannerModel", 
    "OfferBannerWindow", 
    "OfferBannerWindowView", 
    "R", 
    "ResMgr", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "dependency", 
    "g_playerEvents", 
    "getClientLanguage", 
    "getGfImagePath", 
    "isPlayerAccount", 
    "showOfferGiftsWindow"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.offers.offer_banner_window.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IGuiLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.offers.offer_banner_window.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getIcon", 
    "getName", 
    "getTitle", 
    "onClose", 
    "onSelect", 
    "setDescription", 
    "setIcon", 
    "setName", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_appLoader", 
    "_finalize", 
    "_initialize", 
    "_loaded", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onOffersUpdated", 
    "_uiLoader", 
    "_updateVisibility", 
    "destroyBannerWindow", 
    "isLoaded", 
    "serverSettings", 
    "tryLoad"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow._onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow._updateVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow.destroyBannerWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow.tryLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, offerID, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_offersProvider", 
    "_onClose", 
    "_onLoading", 
    "_onSelect", 
    "destroyAsSeen", 
    "offerID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView"
}

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView"
}

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView"
}

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView"
}

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView._onSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView"
}

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView.destroyAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView"
}

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView.offerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView"
}

### gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView"
}

### gui.impl.lobby.offers.offer_banner_window.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.ViewImpl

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

### gui.impl.lobby.offers.offer_banner_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_banner_window.ViewSettings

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

### gui.impl.lobby.offers.offer_banner_window.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_banner_window.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_banner_window.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_banner_window.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_banner_window.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_banner_window.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_banner_window.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_banner_window.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.getGfImagePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imgPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_banner_window.showOfferGiftsWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- gui.impl.lobby.offers.offer_banner_window.OfferBannerModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.setName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerModel._initialize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.getName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.stop (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.fini (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.init (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.start (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.offers.offer_banner_window.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow._updateVisibility (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow.serverSettings (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow.isLoaded (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow.tryLoad (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow._onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow.destroyBannerWindow (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_banner_window - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView.destroyAsSeen (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView._finalize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView._onLoading (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView._onSelect (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView.viewModel (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView._onClose (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView.offerID (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.OfferBannerWindowView._initialize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_banner_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_banner_window.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.offers.offer_banner_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_banner_window.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.offers.offer_banner_window - **IMPORTS** -> BigWorld (Runtime module namespace reference)