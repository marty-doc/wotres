# gui.game_control.reactive_comm.service

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.reactive_comm.service
- **Objects:** 100
- **Updated:** 2026-12-02 11:05:28

## Objects

### gui.game_control.reactive_comm.service

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/reactive_comm/service.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ChannelsEventsSender", 
    "ChannelsManager", 
    "ILobbyContext", 
    "IReactiveCommunicationService", 
    "ReactiveCommunicationService", 
    "SubscriptionClientStatus", 
    "SubscriptionStatus", 
    "absolute_import", 
    "dependency", 
    "deque", 
    "typing", 
    "weakref", 
    "wg_async"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.ChannelsEventsSender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.service.ChannelsEventsSender.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsEventsSender"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.service.ChannelsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_ChannelsManager__callbackIDs", 
    "_ChannelsManager__cancelUnsubscribeCallback", 
    "_ChannelsManager__channels", 
    "_ChannelsManager__cids", 
    "_ChannelsManager__client", 
    "_ChannelsManager__eventsSender", 
    "_ChannelsManager__handleMessageReceived", 
    "_ChannelsManager__handleStatusReceived", 
    "_ChannelsManager__onWebsocketClosed", 
    "_ChannelsManager__onWebsocketMessage", 
    "_ChannelsManager__onWebsocketOpened", 
    "_ChannelsManager__pending", 
    "_ChannelsManager__setUnsubscribeCallback", 
    "_ChannelsManager__tryToCreateClient", 
    "_ChannelsManager__tryToDestroyClient", 
    "_ChannelsManager__tryToTriggerEvents", 
    "_ChannelsManager__tryToTriggerEventsByChannel", 
    "_ChannelsManager__url", 
    "client", 
    "destroy", 
    "flush", 
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessage", 
    "migrate", 
    "subscribe", 
    "unsubscribe", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__cancelUnsubscribeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__handleMessageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__handleStatusReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__onWebsocketClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server, code, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__onWebsocketMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, payload)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__onWebsocketOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__setUnsubscribeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToCreateClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToDestroyClient

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, User Interface

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToTriggerEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToTriggerEventsByChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.service.ChannelsManager.client

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.service.ChannelsManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.game_control.reactive_comm.service.ChannelsManager.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.ChannelsManager.getChannelHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.ChannelsManager.getChannelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.ChannelsManager.getLastMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.ChannelsManager.migrate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.ChannelsManager.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.service.ChannelsManager.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.service.ChannelsManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.reactive_comm.service.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.reactive_comm.service.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.reactive_comm.service.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.reactive_comm.service.IReactiveCommunicationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessageFromChannel", 
    "isChannelSubscriptionAvailable", 
    "onChannelClosed", 
    "onChannelMessage", 
    "onSubscriptionClosed", 
    "subscribeToChannel", 
    "unsubscribeFromChannel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.IReactiveCommunicationService.getChannelHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.IReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.IReactiveCommunicationService.getChannelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.IReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.IReactiveCommunicationService.getLastMessageFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.IReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.IReactiveCommunicationService.isChannelSubscriptionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.IReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.IReactiveCommunicationService.subscribeToChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.IReactiveCommunicationService"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.IReactiveCommunicationService.unsubscribeFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.IReactiveCommunicationService"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ReactiveCommunicationService__addListeners", 
    "_ReactiveCommunicationService__clear", 
    "_ReactiveCommunicationService__lobbyContext", 
    "_ReactiveCommunicationService__onServerSettingsChanged", 
    "_ReactiveCommunicationService__removeListeners", 
    "_ReactiveCommunicationService__update", 
    "fini", 
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessageFromChannel", 
    "isChannelSubscriptionAvailable", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyStarted", 
    "subscribeToChannel", 
    "unsubscribeFromChannel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IReactiveCommunicationService", 
    "gui.game_control.reactive_comm.channel.ChannelsEventsSender"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.getChannelHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.getChannelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.getLastMessageFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.isChannelSubscriptionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.subscribeToChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.unsubscribeFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.reactive_comm.service.SubscriptionClientStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AlreadySubscribed", 
    "Disabled", 
    "InvalidObject", 
    "NameNotAllowed", 
    "NotExists", 
    "Subscribed", 
    "Subscribing", 
    "Unsubscribed", 
    "Unsubscribing", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.service.SubscriptionClientStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.SubscriptionClientStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.service.SubscriptionStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SubscriptionStatus__clientStatus", 
    "_SubscriptionStatus__serverStatus", 
    "client", 
    "isSubscribed", 
    "server"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.SubscriptionStatus.client

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.SubscriptionStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.service.SubscriptionStatus.isSubscribed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.SubscriptionStatus"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.reactive_comm.service.SubscriptionStatus.server

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.SubscriptionStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.service.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.deque"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.service.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.service.deque"
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.reactive_comm.service.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.service.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.deque.extend (Runtime class dictionary)
- gui.game_control.reactive_comm.service.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.deque.appendleft (Runtime class dictionary)
- gui.game_control.reactive_comm.service.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.deque.popleft (Runtime class dictionary)
- gui.game_control.reactive_comm.service.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.deque.pop (Runtime class dictionary)
- gui.game_control.reactive_comm.service.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.deque.remove (Runtime class dictionary)
- gui.game_control.reactive_comm.service.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.deque.append (Runtime class dictionary)
- gui.game_control.reactive_comm.service.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.deque.reverse (Runtime class dictionary)
- gui.game_control.reactive_comm.service.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.deque.count (Runtime class dictionary)
- gui.game_control.reactive_comm.service.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.deque.rotate (Runtime class dictionary)
- gui.game_control.reactive_comm.service.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.deque.clear (Runtime class dictionary)
- gui.game_control.reactive_comm.service.deque - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.deque.extendleft (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **INHERITS** -> skeletons.gui.game_control.IReactiveCommunicationService (Runtime class __bases__)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **INHERITS** -> gui.game_control.reactive_comm.channel.ChannelsEventsSender (Runtime class __bases__)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__addListeners (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService.fini (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService.onLobbyStarted (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__update (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__clear (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__removeListeners (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService.onDisconnected (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.IReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.IReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.IReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.service.IReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.IReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.IReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.SubscriptionStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.service.SubscriptionStatus - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.service.SubscriptionStatus.isSubscribed (Runtime property descriptor)
- gui.game_control.reactive_comm.service.SubscriptionStatus - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.service.SubscriptionStatus.server (Runtime property descriptor)
- gui.game_control.reactive_comm.service.SubscriptionStatus - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.service.SubscriptionStatus.client (Runtime property descriptor)
- gui.game_control.reactive_comm.service.SubscriptionClientStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.service.SubscriptionClientStatus - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.SubscriptionClientStatus._member_type_ (Runtime class dictionary)
- gui.game_control.reactive_comm.service - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.game_control.reactive_comm.service - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.reactive_comm.service.ChannelsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__onWebsocketClosed (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager.migrate (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__cancelUnsubscribeCallback (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__onWebsocketOpened (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToTriggerEventsByChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__setUnsubscribeCallback (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager.subscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager.getChannelStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager.unsubscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager.flush (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToDestroyClient (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.service.ChannelsManager.url (Runtime property descriptor)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager.getChannelHistory (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.service.ChannelsManager.client (Runtime property descriptor)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToCreateClient (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__handleMessageReceived (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToTriggerEvents (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager.getLastMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager.destroy (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__handleStatusReceived (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__onWebsocketMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.service.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.service.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.reactive_comm.service.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.reactive_comm.service - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.reactive_comm.service - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.game_control.reactive_comm.service.ChannelsEventsSender - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.service.ChannelsEventsSender - **DECLARES_METHOD** -> gui.game_control.reactive_comm.service.ChannelsEventsSender.clear (Runtime class dictionary)