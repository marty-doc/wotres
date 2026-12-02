# gui.Scaleform.SystemMessagesInterface

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.Scaleform.SystemMessagesInterface
- **Objects:** 93
- **Updated:** 2026-12-02 11:00:40

## Objects

### gui.Scaleform.SystemMessagesInterface

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/SystemMessagesInterface.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "IAOGASController", 
    "IConnectionManager", 
    "IEventsNotificationsController", 
    "IGameSessionController", 
    "IItemsCache", 
    "ISystemMessages", 
    "KOREA_TIME_TILL_MIDNIGHT", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "PROTO_TYPE", 
    "SCH_CLIENT_MSG_TYPE", 
    "SESSION_CONTROL_TYPE", 
    "SM_TYPE", 
    "SessionControlAuxData", 
    "SystemMessagesInterface", 
    "absolute_import", 
    "account_helpers", 
    "dependency", 
    "g_critMemHandler", 
    "g_playerEvents", 
    "getClientLanguage", 
    "i18n", 
    "proto_getter", 
    "time"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.GUI_SETTINGS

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

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.SystemMessagesInterface.IAOGASController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onNotifyAccount"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Client-Server Communication, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Client-Server Communication, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Client-Server Communication, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IEventsNotificationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getEventsNotifications", 
    "onEventNotificationsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IEventsNotificationsController.getEventsNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IEventsNotificationsController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration, Social Features and Communication

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Statistics and Analytics, Battle Logic, Entities and Components

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration, Social Features and Communication

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IGameSessionController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IItemsCache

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.Scaleform.SystemMessagesInterface.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.IItemsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.ISystemMessages"
}

**Additional Topics:** User Interface, Damage and Destruction, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.KOREA_TIME_TILL_MIDNIGHT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SESSION_CONTROL_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AOGAS", 
    "KOREA_PARENTAL_CONTROL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SessionControlAuxData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SessionControlAuxData(type, timeoutMS)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "timeoutMS", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Timers and Scheduling

### gui.Scaleform.SystemMessagesInterface.SessionControlAuxData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SessionControlAuxData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SessionControlAuxData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SessionControlAuxData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SessionControlAuxData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SessionControlAuxData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SessionControlAuxData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SessionControlAuxData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SessionControlAuxData.timeoutMS

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SessionControlAuxData"
}

**Additional Topics:** User Interface, Platform and System Integration, Timers and Scheduling

### gui.Scaleform.SystemMessagesInterface.SessionControlAuxData.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SessionControlAuxData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_SystemMessagesInterface__AOGAS_onNotifyAccount", 
    "_SystemMessagesInterface__CMD_BLOCK_PREFIX", 
    "_SystemMessagesInterface__PROMO_BLOCK_PREFIX", 
    "_SystemMessagesInterface__checkPremiumAccountExpiry", 
    "_SystemMessagesInterface__clearLobbyListeners", 
    "_SystemMessagesInterface__gameSession_onClientNotify", 
    "_SystemMessagesInterface__onAccountShowGUI", 
    "_SystemMessagesInterface__onAvatarBecomePlayer", 
    "_SystemMessagesInterface__onConnected", 
    "_SystemMessagesInterface__onMemoryCritical", 
    "_SystemMessagesInterface__onReceiveEventNotification", 
    "_SystemMessagesInterface__processNotifications", 
    "aogas", 
    "connectionMgr", 
    "destroy", 
    "eventsNotification", 
    "gameSession", 
    "init", 
    "itemsCache", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "skeletons.gui.system_messages.ISystemMessages"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__AOGAS_onNotifyAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__checkPremiumAccountExpiry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__clearLobbyListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__gameSession_onClientNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionDuration, timeTillMidnight, playTimeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Client-Server Communication, Events and Handlers, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onMemoryCritical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Damage and Destruction, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onReceiveEventNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, added, removed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration, Social Features and Communication

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__processNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifications, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Damage and Destruction, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.g_critMemHandler

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.g_playerEvents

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

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.Scaleform.SystemMessagesInterface.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.SystemMessagesInterface.proto_getter"
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.Scaleform.SystemMessagesInterface.SessionControlAuxData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.SessionControlAuxData - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.SessionControlAuxData.timeoutMS (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.SessionControlAuxData - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SessionControlAuxData._make (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SessionControlAuxData - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SessionControlAuxData._replace (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SessionControlAuxData - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SessionControlAuxData._asdict (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SessionControlAuxData - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.SessionControlAuxData.type (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **INHERITS** -> skeletons.gui.system_messages.ISystemMessages (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onConnected (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.destroy (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__processNotifications (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.pushMessage (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__clearLobbyListeners (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onMemoryCritical (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.pushI18nMessage (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__checkPremiumAccountExpiry (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__gameSession_onClientNotify (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface.init (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onReceiveEventNotification (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__AOGAS_onNotifyAccount (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.SystemMessagesInterface._SystemMessagesInterface__onAvatarBecomePlayer (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- gui.Scaleform.SystemMessagesInterface - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.SystemMessagesInterface.SESSION_CONTROL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.ISystemMessages - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.ISystemMessages.init (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.ISystemMessages - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.ISystemMessages.proto (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.ISystemMessages - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.ISystemMessages.destroy (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.ISystemMessages - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.ISystemMessages - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.SystemMessagesInterface.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IEventsNotificationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.IEventsNotificationsController - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface.IGameSessionController - **DECLARES_PROPERTY** -> gui.Scaleform.SystemMessagesInterface.IGameSessionController.isAdult (Runtime property descriptor)
- gui.Scaleform.SystemMessagesInterface - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.SystemMessagesInterface.IAOGASController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface - **IMPORTS** -> time (Runtime module namespace reference)
- gui.Scaleform.SystemMessagesInterface - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.SystemMessagesInterface.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.SystemMessagesInterface.proto_getter - **DECLARES_METHOD** -> gui.Scaleform.SystemMessagesInterface.proto_getter.get (Runtime class dictionary)