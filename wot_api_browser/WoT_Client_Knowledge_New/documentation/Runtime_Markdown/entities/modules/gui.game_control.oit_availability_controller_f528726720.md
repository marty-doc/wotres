# gui.game_control.oit_availability_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.oit_availability_controller
- **Objects:** 12
- **Updated:** 2026-12-02 11:05:25

## Objects

### gui.game_control.oit_availability_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/oit_availability_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "IOitAvailabilityController", 
    "OitAvailabilityController", 
    "absolute_import", 
    "g_playerEvents", 
    "oitAvailabilitySchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.oit_availability_controller.IOitAvailabilityController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isOitEnabledForPreset"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.oit_availability_controller.IOitAvailabilityController.isOitEnabledForPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qualityLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.oit_availability_controller.IOitAvailabilityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.oit_availability_controller.OitAvailabilityController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_onConfigModelUpdated", 
    "_pushToEngine", 
    "fini", 
    "init", 
    "isOitEnabledForPreset", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer"
  ], 
  "bases": [
    "skeletons.gui.game_control.IOitAvailabilityController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.oit_availability_controller.OitAvailabilityController._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.oit_availability_controller.OitAvailabilityController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.oit_availability_controller.OitAvailabilityController._pushToEngine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.oit_availability_controller.OitAvailabilityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.oit_availability_controller.OitAvailabilityController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.oit_availability_controller.OitAvailabilityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.oit_availability_controller.OitAvailabilityController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.oit_availability_controller.OitAvailabilityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.oit_availability_controller.OitAvailabilityController.isOitEnabledForPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qualityLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.oit_availability_controller.OitAvailabilityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.oit_availability_controller.OitAvailabilityController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.oit_availability_controller.OitAvailabilityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.oit_availability_controller.OitAvailabilityController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.oit_availability_controller.OitAvailabilityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.oit_availability_controller.g_playerEvents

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

## Relationships

- gui.game_control.oit_availability_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.oit_availability_controller.IOitAvailabilityController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.oit_availability_controller.IOitAvailabilityController - **DECLARES_METHOD** -> gui.game_control.oit_availability_controller.IOitAvailabilityController.isOitEnabledForPreset (Runtime class dictionary)
- gui.game_control.oit_availability_controller.OitAvailabilityController - **INHERITS** -> skeletons.gui.game_control.IOitAvailabilityController (Runtime class __bases__)
- gui.game_control.oit_availability_controller.OitAvailabilityController - **DECLARES_METHOD** -> gui.game_control.oit_availability_controller.OitAvailabilityController.fini (Runtime class dictionary)
- gui.game_control.oit_availability_controller.OitAvailabilityController - **DECLARES_METHOD** -> gui.game_control.oit_availability_controller.OitAvailabilityController.init (Runtime class dictionary)
- gui.game_control.oit_availability_controller.OitAvailabilityController - **DECLARES_METHOD** -> gui.game_control.oit_availability_controller.OitAvailabilityController._onConfigModelUpdated (Runtime class dictionary)
- gui.game_control.oit_availability_controller.OitAvailabilityController - **DECLARES_METHOD** -> gui.game_control.oit_availability_controller.OitAvailabilityController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.oit_availability_controller.OitAvailabilityController - **DECLARES_METHOD** -> gui.game_control.oit_availability_controller.OitAvailabilityController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.oit_availability_controller.OitAvailabilityController - **DECLARES_METHOD** -> gui.game_control.oit_availability_controller.OitAvailabilityController._pushToEngine (Runtime class dictionary)
- gui.game_control.oit_availability_controller.OitAvailabilityController - **DECLARES_METHOD** -> gui.game_control.oit_availability_controller.OitAvailabilityController.isOitEnabledForPreset (Runtime class dictionary)
- gui.game_control.oit_availability_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)