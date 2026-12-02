# gui.impl.lobby.page.session_stats_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.page.session_stats_presenter
- **Objects:** 93
- **Updated:** 2026-12-02 11:12:50

## Objects

### gui.impl.lobby.page.session_stats_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/page/session_stats_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "CACHE_SYNC_REASON", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "QUEUE_TYPE", 
    "SessionStatsModel", 
    "SessionStatsPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.IGlobalListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.session_stats_presenter.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.session_stats_presenter.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.session_stats_presenter.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.session_stats_presenter.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.session_stats_presenter.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.session_stats_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.session_stats_presenter.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.page.session_stats_presenter.SessionStatsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBattleCount", 
    "getEnabled", 
    "getSessionStatsEnabled", 
    "getWinback", 
    "setBattleCount", 
    "setEnabled", 
    "setSessionStatsEnabled", 
    "setWinback"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.getBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.getEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.getSessionStatsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.getWinback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.setBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.setSessionStatsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.setWinback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_SessionStatsPresenter__itemsCache", 
    "_SessionStatsPresenter__lobbyContext", 
    "_SessionStatsPresenter__onCacheResync", 
    "_SessionStatsPresenter__onServerSettingChanged", 
    "_SessionStatsPresenter__updateBattleCount", 
    "_SessionStatsPresenter__updateSessionStats", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._SessionStatsPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._SessionStatsPresenter__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._SessionStatsPresenter__updateBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._SessionStatsPresenter__updateSessionStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.session_stats_presenter.ViewComponent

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

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

### gui.impl.lobby.page.session_stats_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.session_stats_presenter.ViewComponent"
}

## Relationships

- gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._SessionStatsPresenter__updateBattleCount (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._SessionStatsPresenter__onServerSettingChanged (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._SessionStatsPresenter__updateSessionStats (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._SessionStatsPresenter__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsPresenter._onLoaded (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.page.session_stats_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.page.session_stats_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.page.session_stats_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.page.session_stats_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.page.session_stats_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.session_stats_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.page.session_stats_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.page.session_stats_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.page.session_stats_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.page.session_stats_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.page.session_stats_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.page.session_stats_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.page.session_stats_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.page.session_stats_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.page.session_stats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsModel - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsModel - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.setBattleCount (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsModel - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.getBattleCount (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsModel - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsModel - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.setSessionStatsEnabled (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsModel - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.getWinback (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsModel - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.setWinback (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsModel - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.getSessionStatsEnabled (Runtime class dictionary)
- gui.impl.lobby.page.session_stats_presenter.SessionStatsModel - **DECLARES_METHOD** -> gui.impl.lobby.page.session_stats_presenter.SessionStatsModel.getEnabled (Runtime class dictionary)