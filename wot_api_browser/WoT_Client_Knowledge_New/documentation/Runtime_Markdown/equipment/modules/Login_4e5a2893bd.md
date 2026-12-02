# Login

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Login
- **Objects:** 17
- **Updated:** 2026-12-02 10:56:59

## Objects

### Login

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/Login.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "LOG_DEBUG", 
    "Login", 
    "PlayerLogin", 
    "absolute_import", 
    "g_playerEvents"
  ]
}

### Login.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### Login.Login

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "handleKeyEvent", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onKickedFromServer", 
    "receiveLoginQueueNumber", 
    "setPeripheryRoutingGroup"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### Login.Login.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Login.Login"
}

**Additional Topics:** Events and Handlers, Controls and Input

### Login.Login.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Login.Login"
}

### Login.Login.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Login.Login"
}

### Login.Login.onKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checkoutPeripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Login.Login"
}

**Additional Topics:** Client-Server Communication

### Login.Login.receiveLoginQueueNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Login.Login"
}

**Additional Topics:** Matchmaker and Matchmaking

### Login.Login.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryRoutingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Login.Login"
}

### Login.PlayerLogin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "handleKeyEvent", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onKickedFromServer", 
    "receiveLoginQueueNumber", 
    "setPeripheryRoutingGroup"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### Login.PlayerLogin.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Login.PlayerLogin"
}

**Additional Topics:** Events and Handlers, Controls and Input

### Login.PlayerLogin.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Login.PlayerLogin"
}

### Login.PlayerLogin.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Login.PlayerLogin"
}

### Login.PlayerLogin.onKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checkoutPeripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Login.PlayerLogin"
}

**Additional Topics:** Client-Server Communication

### Login.PlayerLogin.receiveLoginQueueNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Login.PlayerLogin"
}

**Additional Topics:** Matchmaker and Matchmaking

### Login.PlayerLogin.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryRoutingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Login.PlayerLogin"
}

### Login.g_playerEvents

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

**Additional Topics:** Events and Handlers

## Relationships

- Login.Login - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- Login.Login - **DECLARES_METHOD** -> Login.Login.handleKeyEvent (Runtime class dictionary)
- Login.Login - **DECLARES_METHOD** -> Login.Login.onBecomeNonPlayer (Runtime class dictionary)
- Login.Login - **DECLARES_METHOD** -> Login.Login.onBecomePlayer (Runtime class dictionary)
- Login.Login - **DECLARES_METHOD** -> Login.Login.setPeripheryRoutingGroup (Runtime class dictionary)
- Login.Login - **DECLARES_METHOD** -> Login.Login.onKickedFromServer (Runtime class dictionary)
- Login.Login - **DECLARES_METHOD** -> Login.Login.receiveLoginQueueNumber (Runtime class dictionary)
- Login - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- Login.PlayerLogin - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- Login.PlayerLogin - **DECLARES_METHOD** -> Login.PlayerLogin.handleKeyEvent (Runtime class dictionary)
- Login.PlayerLogin - **DECLARES_METHOD** -> Login.PlayerLogin.onBecomeNonPlayer (Runtime class dictionary)
- Login.PlayerLogin - **DECLARES_METHOD** -> Login.PlayerLogin.onBecomePlayer (Runtime class dictionary)
- Login.PlayerLogin - **DECLARES_METHOD** -> Login.PlayerLogin.setPeripheryRoutingGroup (Runtime class dictionary)
- Login.PlayerLogin - **DECLARES_METHOD** -> Login.PlayerLogin.onKickedFromServer (Runtime class dictionary)
- Login.PlayerLogin - **DECLARES_METHOD** -> Login.PlayerLogin.receiveLoginQueueNumber (Runtime class dictionary)
- Login - **IMPORTS** -> BigWorld (Runtime module namespace reference)