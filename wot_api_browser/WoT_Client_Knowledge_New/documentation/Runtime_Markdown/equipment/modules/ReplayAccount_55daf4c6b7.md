# ReplayAccount

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ReplayAccount
- **Objects:** 46
- **Updated:** 2026-12-02 10:57:03

## Objects

### ReplayAccount

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

server_side_replay/scripts/client/ReplayAccount.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "IConnectionManager", 
    "PlayerReplayAccount", 
    "ReplayAccount", 
    "State", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "enum", 
    "g_playerEvents", 
    "g_replayEvents", 
    "logging", 
    "os", 
    "unicode_from_utf8"
  ]
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.IConnectionManager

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

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Graphics and Rendering, Replays and Battle Recording

### ReplayAccount.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayAccount.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Replays and Battle Recording

### ReplayAccount.PlayerReplayAccount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ReplayAccount__onReplayTerminated", 
    "_ReplayAccount__start", 
    "_ReplayAccount__stop", 
    "connectionMgr", 
    "handleKeyEvent", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onKickedFromServer"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.PlayerReplayAccount._ReplayAccount__onReplayTerminated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.PlayerReplayAccount"
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.PlayerReplayAccount._ReplayAccount__start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.PlayerReplayAccount"
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.PlayerReplayAccount._ReplayAccount__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.PlayerReplayAccount"
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.PlayerReplayAccount.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.PlayerReplayAccount"
}

**Additional Topics:** Events and Handlers, Controls and Input, Replays and Battle Recording

### ReplayAccount.PlayerReplayAccount.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.PlayerReplayAccount"
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.PlayerReplayAccount.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.PlayerReplayAccount"
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.PlayerReplayAccount.onKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.PlayerReplayAccount"
}

**Additional Topics:** Client-Server Communication, Replays and Battle Recording

### ReplayAccount.ReplayAccount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ReplayAccount__onReplayTerminated", 
    "_ReplayAccount__start", 
    "_ReplayAccount__stop", 
    "connectionMgr", 
    "handleKeyEvent", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onKickedFromServer"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.ReplayAccount._ReplayAccount__onReplayTerminated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.ReplayAccount"
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.ReplayAccount._ReplayAccount__start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.ReplayAccount"
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.ReplayAccount._ReplayAccount__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.ReplayAccount"
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.ReplayAccount.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.ReplayAccount"
}

**Additional Topics:** Events and Handlers, Controls and Input, Replays and Battle Recording

### ReplayAccount.ReplayAccount.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.ReplayAccount"
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.ReplayAccount.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.ReplayAccount"
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.ReplayAccount.onKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.ReplayAccount"
}

**Additional Topics:** Client-Server Communication, Replays and Battle Recording

### ReplayAccount.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "FINISHED_PLAYBACK", 
    "PRE_START_REPLAY", 
    "STARTED_PLAYBACK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Replays and Battle Recording

### ReplayAccount.State._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayAccount.State"
}

**Additional Topics:** Localization and Text, Replays and Battle Recording

### ReplayAccount._logger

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

**Additional Topics:** Logging and Diagnostics, Replays and Battle Recording

### ReplayAccount.g_playerEvents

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

**Additional Topics:** Events and Handlers, Replays and Battle Recording

### ReplayAccount.g_replayEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Events and Handlers, Replays and Battle Recording

### ReplayAccount.unicode_from_utf8

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Replays and Battle Recording

## Relationships

- ReplayAccount - **IMPORTS** -> enum (Runtime module namespace reference)
- ReplayAccount - **IMPORTS** -> logging (Runtime module namespace reference)
- ReplayAccount - **IMPORTS** -> os (Runtime module namespace reference)
- ReplayAccount - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- ReplayAccount - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- ReplayAccount - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- ReplayAccount - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- ReplayAccount.State - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- ReplayAccount.State - **DECLARES_METHOD** -> ReplayAccount.State._member_type_ (Runtime class dictionary)
- ReplayAccount.ReplayAccount - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- ReplayAccount.ReplayAccount - **DECLARES_METHOD** -> ReplayAccount.ReplayAccount.handleKeyEvent (Runtime class dictionary)
- ReplayAccount.ReplayAccount - **DECLARES_METHOD** -> ReplayAccount.ReplayAccount.onBecomeNonPlayer (Runtime class dictionary)
- ReplayAccount.ReplayAccount - **DECLARES_METHOD** -> ReplayAccount.ReplayAccount._ReplayAccount__stop (Runtime class dictionary)
- ReplayAccount.ReplayAccount - **DECLARES_METHOD** -> ReplayAccount.ReplayAccount.onBecomePlayer (Runtime class dictionary)
- ReplayAccount.ReplayAccount - **DECLARES_METHOD** -> ReplayAccount.ReplayAccount._ReplayAccount__onReplayTerminated (Runtime class dictionary)
- ReplayAccount.ReplayAccount - **DECLARES_METHOD** -> ReplayAccount.ReplayAccount.onKickedFromServer (Runtime class dictionary)
- ReplayAccount.ReplayAccount - **DECLARES_METHOD** -> ReplayAccount.ReplayAccount._ReplayAccount__start (Runtime class dictionary)
- ReplayAccount - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- ReplayAccount.PlayerReplayAccount - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- ReplayAccount.PlayerReplayAccount - **DECLARES_METHOD** -> ReplayAccount.PlayerReplayAccount.handleKeyEvent (Runtime class dictionary)
- ReplayAccount.PlayerReplayAccount - **DECLARES_METHOD** -> ReplayAccount.PlayerReplayAccount.onBecomeNonPlayer (Runtime class dictionary)
- ReplayAccount.PlayerReplayAccount - **DECLARES_METHOD** -> ReplayAccount.PlayerReplayAccount._ReplayAccount__stop (Runtime class dictionary)
- ReplayAccount.PlayerReplayAccount - **DECLARES_METHOD** -> ReplayAccount.PlayerReplayAccount.onBecomePlayer (Runtime class dictionary)
- ReplayAccount.PlayerReplayAccount - **DECLARES_METHOD** -> ReplayAccount.PlayerReplayAccount._ReplayAccount__onReplayTerminated (Runtime class dictionary)
- ReplayAccount.PlayerReplayAccount - **DECLARES_METHOD** -> ReplayAccount.PlayerReplayAccount.onKickedFromServer (Runtime class dictionary)
- ReplayAccount.PlayerReplayAccount - **DECLARES_METHOD** -> ReplayAccount.PlayerReplayAccount._ReplayAccount__start (Runtime class dictionary)
- ReplayAccount.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ReplayAccount.IConnectionManager - **DECLARES_METHOD** -> ReplayAccount.IConnectionManager.initiateConnection (Runtime class dictionary)
- ReplayAccount.IConnectionManager - **DECLARES_METHOD** -> ReplayAccount.IConnectionManager.isConnected (Runtime class dictionary)
- ReplayAccount.IConnectionManager - **DECLARES_PROPERTY** -> ReplayAccount.IConnectionManager.serverUserName (Runtime property descriptor)
- ReplayAccount.IConnectionManager - **DECLARES_METHOD** -> ReplayAccount.IConnectionManager.setLastLogin (Runtime class dictionary)
- ReplayAccount.IConnectionManager - **DECLARES_PROPERTY** -> ReplayAccount.IConnectionManager.connectionMethod (Runtime property descriptor)
- ReplayAccount.IConnectionManager - **DECLARES_METHOD** -> ReplayAccount.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- ReplayAccount.IConnectionManager - **DECLARES_PROPERTY** -> ReplayAccount.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- ReplayAccount.IConnectionManager - **DECLARES_PROPERTY** -> ReplayAccount.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- ReplayAccount.IConnectionManager - **DECLARES_METHOD** -> ReplayAccount.IConnectionManager.isDisconnected (Runtime class dictionary)
- ReplayAccount.IConnectionManager - **DECLARES_PROPERTY** -> ReplayAccount.IConnectionManager.areaID (Runtime property descriptor)
- ReplayAccount.IConnectionManager - **DECLARES_PROPERTY** -> ReplayAccount.IConnectionManager.loginName (Runtime property descriptor)
- ReplayAccount.IConnectionManager - **DECLARES_METHOD** -> ReplayAccount.IConnectionManager.disconnect (Runtime class dictionary)
- ReplayAccount.IConnectionManager - **DECLARES_METHOD** -> ReplayAccount.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- ReplayAccount.IConnectionManager - **DECLARES_PROPERTY** -> ReplayAccount.IConnectionManager.url (Runtime property descriptor)
- ReplayAccount.IConnectionManager - **DECLARES_METHOD** -> ReplayAccount.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- ReplayAccount.IConnectionManager - **DECLARES_PROPERTY** -> ReplayAccount.IConnectionManager.lastLoginName (Runtime property descriptor)
- ReplayAccount.IConnectionManager - **DECLARES_PROPERTY** -> ReplayAccount.IConnectionManager.availableHosts (Runtime property descriptor)
- ReplayAccount.IConnectionManager - **DECLARES_METHOD** -> ReplayAccount.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- ReplayAccount.IConnectionManager - **DECLARES_PROPERTY** -> ReplayAccount.IConnectionManager.databaseID (Runtime property descriptor)
- ReplayAccount.IConnectionManager - **DECLARES_METHOD** -> ReplayAccount.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- ReplayAccount.IConnectionManager - **DECLARES_PROPERTY** -> ReplayAccount.IConnectionManager.peripheryID (Runtime property descriptor)
- ReplayAccount.IConnectionManager - **DECLARES_METHOD** -> ReplayAccount.IConnectionManager.isStandalone (Runtime class dictionary)
- ReplayAccount - **IMPORTS** -> BigWorld (Runtime module namespace reference)