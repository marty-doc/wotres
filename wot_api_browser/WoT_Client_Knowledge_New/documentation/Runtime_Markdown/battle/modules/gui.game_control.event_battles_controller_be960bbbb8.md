# gui.game_control.event_battles_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.game_control.event_battles_controller
- **Objects:** 105
- **Updated:** 2026-12-02 11:05:17

## Objects

### gui.game_control.event_battles_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/event_battles_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Event", 
    "EventBattlesController", 
    "IEventBattlesController", 
    "ILobbyContext", 
    "Notifiable", 
    "SeasonProvider", 
    "SimpleNotifier", 
    "absolute_import", 
    "dependency", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.EventBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_EventBattlesController__clear", 
    "_EventBattlesController__getTimer", 
    "_EventBattlesController__lobbyContext", 
    "_EventBattlesController__onServerSettingsChanged", 
    "_EventBattlesController__resetTimer", 
    "_EventBattlesController__timerUpdate", 
    "_EventBattlesController__updateEventBattlesSettings", 
    "fini", 
    "getConfig", 
    "getModeSettings", 
    "init", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected"
  ], 
  "bases": [
    "skeletons.gui.game_control.IEventBattlesController", 
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__getTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__resetTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__timerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__updateEventBattlesSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.EventBattlesController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.IEventBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getConfig", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onPrimeTimeStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.IEventBattlesController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.IEventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.IEventBattlesController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.IEventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.IEventBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.IEventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.IEventBattlesController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.IEventBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.ILobbyContext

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_ALERT_DATA_CLASS", 
    "_PERIOD_INFO_CLASS", 
    "_SeasonProvider__connectionMgr", 
    "_SeasonProvider__getNow", 
    "_SeasonProvider__getSeasonSettings", 
    "_createSeason", 
    "_getAlertBlockData", 
    "_getAllPeripheryIDs", 
    "_getHostList", 
    "_hasPrimeStatusServer", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getMinNonZeroPrimeDelta", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider._ALERT_DATA_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider._PERIOD_INFO_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider._SeasonProvider__getNow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider._createSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleInfo, seasonData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider._getAlertBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider._getAllPeripheryIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider._getHostList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider._hasPrimeStatusServer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.SeasonProvider.getAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getClosestStateChangeTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getEventEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getNextSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getPreviousSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getQuestsTimerLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getSeasonsPassed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.event_battles_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.isInPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.isNotSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SeasonProvider.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SimpleNotifier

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.event_battles_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.event_battles_controller.SimpleNotifier"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.game_control.event_battles_controller.SeasonProvider - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider._PERIOD_INFO_CLASS (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider._createSeason (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider._getHostList (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider._ALERT_DATA_CLASS (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.event_battles_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.event_battles_controller.SimpleNotifier - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.event_battles_controller.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.event_battles_controller.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.event_battles_controller.IEventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.IEventBattlesController.getConfig (Runtime class dictionary)
- gui.game_control.event_battles_controller.IEventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.IEventBattlesController.isAvailable (Runtime class dictionary)
- gui.game_control.event_battles_controller.IEventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.IEventBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.event_battles_controller.IEventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.IEventBattlesController.isFrozen (Runtime class dictionary)
- gui.game_control.event_battles_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.event_battles_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.event_battles_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.event_battles_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.event_battles_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.event_battles_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.event_battles_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.event_battles_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.event_battles_controller.EventBattlesController - **INHERITS** -> skeletons.gui.game_control.IEventBattlesController (Runtime class __bases__)
- gui.game_control.event_battles_controller.EventBattlesController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.event_battles_controller.EventBattlesController - **INHERITS** -> gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController.onDisconnected (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__updateEventBattlesSettings (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController.fini (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__timerUpdate (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController.getModeSettings (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__getTimer (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__clear (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController.isFrozen (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController.init (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController.getConfig (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController.isAvailable (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__resetTimer (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.event_battles_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.event_battles_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.event_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.event_battles_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.event_battles_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.event_battles_controller - **IMPORTS** -> Event (Runtime module namespace reference)