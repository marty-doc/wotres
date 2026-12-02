# gui.impl.lobby.hangar.presenters.main_menu_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.main_menu_presenter
- **Objects:** 124
- **Updated:** 2026-12-02 11:12:12

## Objects

### gui.impl.lobby.hangar.presenters.main_menu_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ClanEmblemsHelper", 
    "DAILY_QUESTS_CONFIG", 
    "GF_RES_PROTOCOL", 
    "IGlobalListener", 
    "ILobbyContext", 
    "ITechTreeEventsListener", 
    "MainMenuModel", 
    "MainMenuPresenter", 
    "PM_SWITCHES", 
    "PremiumConfigs", 
    "ViewComponent", 
    "ViewStatus", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "fillMenuItems", 
    "g_clanCache", 
    "g_playerEvents", 
    "getTextureLinkByID", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ClanEmblemsHelper__default", 
    "_ClanEmblemsHelper__makeRequest", 
    "getDefaultClanEmblem", 
    "onClanEmblem128x128Received", 
    "onClanEmblem16x16Received", 
    "onClanEmblem256x256Received", 
    "onClanEmblem32x32Received", 
    "onClanEmblem64x64Received", 
    "requestClanEmblem128x128", 
    "requestClanEmblem16x16", 
    "requestClanEmblem256x256", 
    "requestClanEmblem32x32", 
    "requestClanEmblem64x64"
  ], 
  "bases": [
    "gui.shared.image_helper.ImageHelper"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, size, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.getDefaultClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.onClanEmblem128x128Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.onClanEmblem16x16Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.onClanEmblem256x256Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.onClanEmblem32x32Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.onClanEmblem64x64Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.requestClanEmblem128x128

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.requestClanEmblem16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.requestClanEmblem256x256

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.requestClanEmblem32x32

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.requestClanEmblem64x64

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.DAILY_QUESTS_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

daily_quests_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.hangar.presenters.main_menu_presenter.GF_RES_PROTOCOL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CACHED_IMG", 
    "CAMO", 
    "IMG", 
    "PNUM", 
    "SWF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Networking and Protocols

### gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "actions", 
    "fini", 
    "getActiveAction", 
    "getFinishTime", 
    "getNations", 
    "getTimeTillEnd", 
    "getUserName", 
    "getVehicles", 
    "hasActiveAction", 
    "init", 
    "onEventsUpdated", 
    "onSettingsChanged", 
    "setNationViewed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.actions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.getActiveAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.getNations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.getTimeTillEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.getVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.hasActiveAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.setNationViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ACHIEVEMENTS", 
    "BARRACKS", 
    "CLANS", 
    "MISSIONS", 
    "MODE_SELECTOR", 
    "PERSONAL_MISSIONS", 
    "REPLAYS", 
    "SHOP", 
    "STORAGE", 
    "TECHTREE", 
    "TOURNAMENT", 
    "_initialize", 
    "getClanEmblem", 
    "getHasTechTreeEvents", 
    "getMenuItems", 
    "getMenuItemsType", 
    "getModeId", 
    "getModeName", 
    "onNavigate", 
    "setClanEmblem", 
    "setHasTechTreeEvents", 
    "setMenuItems", 
    "setModeId", 
    "setModeName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.getClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.getHasTechTreeEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.getMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.getMenuItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.getModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.getModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.setClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.setHasTechTreeEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.setMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.setModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.setModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_MainMenuPresenter__clansMenuItemExists", 
    "_MainMenuPresenter__lobbyContext", 
    "_MainMenuPresenter__onServerSettingsChanged", 
    "_MainMenuPresenter__removeClanIconFromMemory", 
    "_MainMenuPresenter__requestClanEmblem", 
    "_MainMenuPresenter__techTreeEventsListener", 
    "_MainMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_navigateTo", 
    "_onLoading", 
    "onClanEmblem32x32Received", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._MainMenuPresenter__requestClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._MainMenuPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._navigateTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter.onClanEmblem32x32Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.PM_SWITCHES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.PremiumConfigs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Store and Purchases

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter._logger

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.hangar.presenters.main_menu_presenter.fillMenuItems

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.main_menu_presenter.getTextureLinkByID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text, Graphics and Rendering

## Relationships

- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.PM_SWITCHES - **INHERITS** -> potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.main_menu_presenter - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.main_menu_presenter - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **INHERITS** -> gui.shared.image_helper.ImageHelper (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.requestClanEmblem128x128 (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.requestClanEmblem256x256 (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.getDefaultClanEmblem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.onClanEmblem64x64Received (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.onClanEmblem256x256Received (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.onClanEmblem128x128Received (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.onClanEmblem16x16Received (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.requestClanEmblem16x16 (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.onClanEmblem32x32Received (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.requestClanEmblem32x32 (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ClanEmblemsHelper.requestClanEmblem64x64 (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.GF_RES_PROTOCOL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.getActiveAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.setNationViewed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.getFinishTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.getVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.getNations (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.hasActiveAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.actions (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.getTimeTillEnd (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.ITechTreeEventsListener.getUserName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.main_menu_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.setClanEmblem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.setHasTechTreeEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.getClanEmblem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.getModeName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.getMenuItemsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.setModeName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.getMenuItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.setMenuItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.getHasTechTreeEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.setModeId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuModel.getModeId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **INHERITS** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._navigateTo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.main_menu_presenter.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)