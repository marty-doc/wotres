# gui.clans.cache_providers.missions_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.cache_providers.missions_provider
- **Objects:** 63
- **Updated:** 2026-12-02 11:04:47

## Objects

### gui.clans.cache_providers.missions_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/cache_providers/missions_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "ClientMissionsProvider", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "IBaseProvider", 
    "IGlobalListener", 
    "ILobbyContext", 
    "QUESTS_ALIASES", 
    "ServicesLocator", 
    "TIME_TO_UPDATE_HANGAR_FLAG", 
    "adisp_process", 
    "dependency", 
    "events", 
    "g_eventBus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ClientMissionsProvider__onMissionsActivate", 
    "_ClientMissionsProvider__onMissionsDeactivate", 
    "_ClientMissionsProvider__onMissionsTabChanged", 
    "_ClientMissionsProvider__onServerSettingChanged", 
    "_ClientMissionsProvider__requestEventboardsData", 
    "_ClientMissionsProvider__showElenPopupDlg", 
    "_ClientMissionsProvider__startEventboardsTimer", 
    "_ClientMissionsProvider__stopEventboardsTimer", 
    "_ClientMissionsProvider__updateEventboardsFlagTimer", 
    "_ClientMissionsProvider__updateEventboardsTimer", 
    "lobbyContext", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.clans.cache_providers.base_provider.IBaseProvider", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onMissionsActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onMissionsDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onMissionsTabChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__requestEventboardsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__showElenPopupDlg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__startEventboardsTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__stopEventboardsTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__updateEventboardsFlagTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__updateEventboardsTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.IBaseProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.IBaseProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.IBaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.IBaseProvider.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.IBaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.IGlobalListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.clans.cache_providers.missions_provider.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.clans.cache_providers.missions_provider.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.cache_providers.missions_provider.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.clans.cache_providers.missions_provider.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.cache_providers.missions_provider.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.clans.cache_providers.missions_provider.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.clans.cache_providers.missions_provider.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.clans.cache_providers.missions_provider.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.clans.cache_providers.missions_provider.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.clans.cache_providers.missions_provider.QUESTS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.clans.cache_providers.missions_provider.ServicesLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "appLoader", 
    "battleResults", 
    "boosterStateProvider", 
    "clear", 
    "connectionMgr", 
    "eventsCache", 
    "eventsController", 
    "gameState", 
    "gameplay", 
    "goodiesCache", 
    "hangarSpace", 
    "itemsCache", 
    "lobbyContext", 
    "loginManager", 
    "offersProvider", 
    "onDisconnected", 
    "rareAchievesCache", 
    "settingsCache", 
    "settingsCore", 
    "soundCtrl", 
    "statsCollector", 
    "uiLoggingCore", 
    "webCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ServicesLocator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ServicesLocator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.ServicesLocator.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.missions_provider.ServicesLocator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.missions_provider.TIME_TO_UPDATE_HANGAR_FLAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.clans.cache_providers.missions_provider.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.clans.cache_providers.missions_provider.QUESTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.ServicesLocator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.ServicesLocator - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ServicesLocator.onDisconnected (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ServicesLocator - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ServicesLocator.clear (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IBaseProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IBaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.IBaseProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.IBaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.IBaseProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **INHERITS** -> gui.clans.cache_providers.base_provider.IBaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onServerSettingChanged (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onMissionsTabChanged (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onMissionsDeactivate (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ClientMissionsProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__startEventboardsTimer (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__showElenPopupDlg (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ClientMissionsProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onMissionsActivate (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__stopEventboardsTimer (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__updateEventboardsFlagTimer (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__requestEventboardsData (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__updateEventboardsTimer (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.clans.cache_providers.missions_provider - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.clans.cache_providers.missions_provider.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IGlobalListener - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.IGlobalListener - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.IGlobalListener - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.IGlobalListener - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.clans.cache_providers.missions_provider - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_PROPERTY** -> gui.clans.cache_providers.missions_provider.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.update (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.clear (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_PROPERTY** -> gui.clans.cache_providers.missions_provider.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.clans.cache_providers.missions_provider.ILobbyContext - **DECLARES_METHOD** -> gui.clans.cache_providers.missions_provider.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)