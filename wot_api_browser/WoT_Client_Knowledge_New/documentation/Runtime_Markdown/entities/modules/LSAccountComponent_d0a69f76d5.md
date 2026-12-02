# LSAccountComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSAccountComponent
- **Objects:** 50
- **Updated:** 2026-12-02 10:56:55

## Objects

### LSAccountComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSAccountComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AccountCommands", 
    "BaseAccountExtensionComponent", 
    "CMD_LS_ARTEFACT_OPEN", 
    "CMD_LS_BUY_BUNDLE", 
    "CMD_LS_LOCK_TOKEN", 
    "CMD_LS_UNLOCK_TOKEN", 
    "DIFFICULTY_TOKEN_TO_LEVEL", 
    "IConnectionManager", 
    "LSAccountComponent", 
    "LSInfoSessionCache", 
    "absolute_import", 
    "clearNewStatusUnlockLevel", 
    "dependency", 
    "events", 
    "last_stand_constants", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.BaseAccountExtensionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "account", 
    "base", 
    "instance"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### LSAccountComponent.BaseAccountExtensionComponent.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### LSAccountComponent.BaseAccountExtensionComponent.base

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### LSAccountComponent.BaseAccountExtensionComponent.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### LSAccountComponent.CMD_LS_ARTEFACT_OPEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30202

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.CMD_LS_BUY_BUNDLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30203

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### LSAccountComponent.CMD_LS_LOCK_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30201

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.CMD_LS_UNLOCK_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.IConnectionManager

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

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### LSAccountComponent.LSAccountComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "buyBundle", 
    "curDay", 
    "dequeueBattle", 
    "enqueueBattle", 
    "lockToken", 
    "openArtefact", 
    "unlockToken", 
    "vehicleDailyCompleted"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.LSAccountComponent.buyBundle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### LSAccountComponent.LSAccountComponent.curDay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.LSAccountComponent.dequeueBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### LSAccountComponent.LSAccountComponent.enqueueBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### LSAccountComponent.LSAccountComponent.lockToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.LSAccountComponent.openArtefact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.LSAccountComponent.unlockToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.LSAccountComponent.vehicleDailyCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSAccountComponent.LSInfoSessionCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DATA_KEY", 
    "_LSInfoSessionCache__deleteInstance", 
    "_onClientSynchronize", 
    "cache", 
    "curDay", 
    "init", 
    "vehicleDailyCompleted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.LSInfoSessionCache._LSInfoSessionCache__deleteInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.LSInfoSessionCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.LSInfoSessionCache._onClientSynchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.LSInfoSessionCache"
}

**Additional Topics:** Client-Server Communication

### LSAccountComponent.LSInfoSessionCache.curDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.LSInfoSessionCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.LSInfoSessionCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.LSInfoSessionCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.LSInfoSessionCache.vehicleDailyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSAccountComponent.LSInfoSessionCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSAccountComponent.clearNewStatusUnlockLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSAccountComponent.events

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### LSAccountComponent.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- LSAccountComponent.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSAccountComponent.IConnectionManager - **DECLARES_METHOD** -> LSAccountComponent.IConnectionManager.initiateConnection (Runtime class dictionary)
- LSAccountComponent.IConnectionManager - **DECLARES_METHOD** -> LSAccountComponent.IConnectionManager.isConnected (Runtime class dictionary)
- LSAccountComponent.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountComponent.IConnectionManager.serverUserName (Runtime property descriptor)
- LSAccountComponent.IConnectionManager - **DECLARES_METHOD** -> LSAccountComponent.IConnectionManager.setLastLogin (Runtime class dictionary)
- LSAccountComponent.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountComponent.IConnectionManager.connectionMethod (Runtime property descriptor)
- LSAccountComponent.IConnectionManager - **DECLARES_METHOD** -> LSAccountComponent.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- LSAccountComponent.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountComponent.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- LSAccountComponent.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountComponent.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- LSAccountComponent.IConnectionManager - **DECLARES_METHOD** -> LSAccountComponent.IConnectionManager.isDisconnected (Runtime class dictionary)
- LSAccountComponent.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountComponent.IConnectionManager.areaID (Runtime property descriptor)
- LSAccountComponent.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountComponent.IConnectionManager.loginName (Runtime property descriptor)
- LSAccountComponent.IConnectionManager - **DECLARES_METHOD** -> LSAccountComponent.IConnectionManager.disconnect (Runtime class dictionary)
- LSAccountComponent.IConnectionManager - **DECLARES_METHOD** -> LSAccountComponent.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- LSAccountComponent.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountComponent.IConnectionManager.url (Runtime property descriptor)
- LSAccountComponent.IConnectionManager - **DECLARES_METHOD** -> LSAccountComponent.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- LSAccountComponent.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountComponent.IConnectionManager.lastLoginName (Runtime property descriptor)
- LSAccountComponent.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountComponent.IConnectionManager.availableHosts (Runtime property descriptor)
- LSAccountComponent.IConnectionManager - **DECLARES_METHOD** -> LSAccountComponent.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- LSAccountComponent.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountComponent.IConnectionManager.databaseID (Runtime property descriptor)
- LSAccountComponent.IConnectionManager - **DECLARES_METHOD** -> LSAccountComponent.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- LSAccountComponent.IConnectionManager - **DECLARES_PROPERTY** -> LSAccountComponent.IConnectionManager.peripheryID (Runtime property descriptor)
- LSAccountComponent.IConnectionManager - **DECLARES_METHOD** -> LSAccountComponent.IConnectionManager.isStandalone (Runtime class dictionary)
- LSAccountComponent.LSInfoSessionCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSAccountComponent.LSInfoSessionCache - **DECLARES_METHOD** -> LSAccountComponent.LSInfoSessionCache._onClientSynchronize (Runtime class dictionary)
- LSAccountComponent.LSInfoSessionCache - **DECLARES_METHOD** -> LSAccountComponent.LSInfoSessionCache._LSInfoSessionCache__deleteInstance (Runtime class dictionary)
- LSAccountComponent.LSInfoSessionCache - **DECLARES_METHOD** -> LSAccountComponent.LSInfoSessionCache.vehicleDailyCompleted (Runtime class dictionary)
- LSAccountComponent.LSInfoSessionCache - **DECLARES_METHOD** -> LSAccountComponent.LSInfoSessionCache.init (Runtime class dictionary)
- LSAccountComponent.LSInfoSessionCache - **DECLARES_METHOD** -> LSAccountComponent.LSInfoSessionCache.curDay (Runtime class dictionary)
- LSAccountComponent - **IMPORTS** -> last_stand_common.last_stand_constants (Runtime module namespace reference)
- LSAccountComponent - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- LSAccountComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- LSAccountComponent.LSAccountComponent - **INHERITS** -> BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- LSAccountComponent.LSAccountComponent - **DECLARES_METHOD** -> LSAccountComponent.LSAccountComponent.buyBundle (Runtime class dictionary)
- LSAccountComponent.LSAccountComponent - **DECLARES_METHOD** -> LSAccountComponent.LSAccountComponent.unlockToken (Runtime class dictionary)
- LSAccountComponent.LSAccountComponent - **DECLARES_METHOD** -> LSAccountComponent.LSAccountComponent.dequeueBattle (Runtime class dictionary)
- LSAccountComponent.LSAccountComponent - **DECLARES_METHOD** -> LSAccountComponent.LSAccountComponent.openArtefact (Runtime class dictionary)
- LSAccountComponent.LSAccountComponent - **DECLARES_PROPERTY** -> LSAccountComponent.LSAccountComponent.vehicleDailyCompleted (Runtime property descriptor)
- LSAccountComponent.LSAccountComponent - **DECLARES_METHOD** -> LSAccountComponent.LSAccountComponent.enqueueBattle (Runtime class dictionary)
- LSAccountComponent.LSAccountComponent - **DECLARES_PROPERTY** -> LSAccountComponent.LSAccountComponent.curDay (Runtime property descriptor)
- LSAccountComponent.LSAccountComponent - **DECLARES_METHOD** -> LSAccountComponent.LSAccountComponent.lockToken (Runtime class dictionary)
- LSAccountComponent.BaseAccountExtensionComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- LSAccountComponent.BaseAccountExtensionComponent - **DECLARES_METHOD** -> LSAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- LSAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> LSAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- LSAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> LSAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- LSAccountComponent - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)