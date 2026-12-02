# gui.game_control.commendations_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.commendations_controller
- **Objects:** 24
- **Updated:** 2026-12-02 11:05:15

## Objects

### gui.game_control.commendations_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/commendations_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CommendationsController", 
    "Enum", 
    "Event", 
    "ICommendationsController", 
    "NotificationTypeTemplate", 
    "SM_TYPE", 
    "SystemMessages", 
    "absolute_import", 
    "commendationsConfigSchema", 
    "g_playerEvents", 
    "settings"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.CommendationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_notifyClient", 
    "_onConfigModelUpdated", 
    "_processSwitchNotifications", 
    "_updateLocalCache", 
    "fini", 
    "init", 
    "isCommendationsEnabled", 
    "isLiveTagsEnabled", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer"
  ], 
  "bases": [
    "skeletons.gui.game_control.ICommendationsController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.CommendationsController._notifyClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastSeenStatus, currentStatus, notifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.commendations_controller.CommendationsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.commendations_controller.CommendationsController._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.commendations_controller.CommendationsController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.commendations_controller.CommendationsController._processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.commendations_controller.CommendationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.commendations_controller.CommendationsController._updateLocalCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.commendations_controller.CommendationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.CommendationsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.commendations_controller.CommendationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.CommendationsController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.commendations_controller.CommendationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.CommendationsController.isCommendationsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.commendations_controller.CommendationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.CommendationsController.isLiveTagsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.commendations_controller.CommendationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.CommendationsController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.commendations_controller.CommendationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.CommendationsController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.commendations_controller.CommendationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.CommendationsController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.commendations_controller.CommendationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.commendations_controller.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.commendations_controller.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.ICommendationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isCommendationsEnabled", 
    "isLiveTagsEnabled", 
    "onSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.ICommendationsController.isCommendationsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.commendations_controller.ICommendationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.ICommendationsController.isLiveTagsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.commendations_controller.ICommendationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.commendations_controller.NotificationTypeTemplate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "LIVE_TAGS", 
    "MESSAGES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getDisable", 
    "getEnable"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.commendations_controller.NotificationTypeTemplate._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.commendations_controller.NotificationTypeTemplate"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.commendations_controller.NotificationTypeTemplate.getDisable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.commendations_controller.NotificationTypeTemplate"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.commendations_controller.NotificationTypeTemplate.getEnable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.commendations_controller.NotificationTypeTemplate"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.commendations_controller.g_playerEvents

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

- gui.game_control.commendations_controller.ICommendationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.commendations_controller.ICommendationsController - **DECLARES_PROPERTY** -> gui.game_control.commendations_controller.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- gui.game_control.commendations_controller.ICommendationsController - **DECLARES_PROPERTY** -> gui.game_control.commendations_controller.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- gui.game_control.commendations_controller - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)
- gui.game_control.commendations_controller.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.commendations_controller.Enum - **DECLARES_METHOD** -> gui.game_control.commendations_controller.Enum._member_type_ (Runtime class dictionary)
- gui.game_control.commendations_controller.Enum - **DECLARES_METHOD** -> gui.game_control.commendations_controller.Enum._convert (Runtime class dictionary)
- gui.game_control.commendations_controller.NotificationTypeTemplate - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.commendations_controller.NotificationTypeTemplate - **DECLARES_PROPERTY** -> gui.game_control.commendations_controller.NotificationTypeTemplate.getEnable (Runtime property descriptor)
- gui.game_control.commendations_controller.NotificationTypeTemplate - **DECLARES_METHOD** -> gui.game_control.commendations_controller.NotificationTypeTemplate._member_type_ (Runtime class dictionary)
- gui.game_control.commendations_controller.NotificationTypeTemplate - **DECLARES_PROPERTY** -> gui.game_control.commendations_controller.NotificationTypeTemplate.getDisable (Runtime property descriptor)
- gui.game_control.commendations_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.commendations_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.commendations_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_control.commendations_controller.CommendationsController - **INHERITS** -> skeletons.gui.game_control.ICommendationsController (Runtime class __bases__)
- gui.game_control.commendations_controller.CommendationsController - **DECLARES_METHOD** -> gui.game_control.commendations_controller.CommendationsController._processSwitchNotifications (Runtime class dictionary)
- gui.game_control.commendations_controller.CommendationsController - **DECLARES_PROPERTY** -> gui.game_control.commendations_controller.CommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- gui.game_control.commendations_controller.CommendationsController - **DECLARES_PROPERTY** -> gui.game_control.commendations_controller.CommendationsController.isCommendationsEnabled (Runtime property descriptor)
- gui.game_control.commendations_controller.CommendationsController - **DECLARES_METHOD** -> gui.game_control.commendations_controller.CommendationsController._notifyClient (Runtime class dictionary)
- gui.game_control.commendations_controller.CommendationsController - **DECLARES_METHOD** -> gui.game_control.commendations_controller.CommendationsController.fini (Runtime class dictionary)
- gui.game_control.commendations_controller.CommendationsController - **DECLARES_METHOD** -> gui.game_control.commendations_controller.CommendationsController.init (Runtime class dictionary)
- gui.game_control.commendations_controller.CommendationsController - **DECLARES_METHOD** -> gui.game_control.commendations_controller.CommendationsController._onConfigModelUpdated (Runtime class dictionary)
- gui.game_control.commendations_controller.CommendationsController - **DECLARES_METHOD** -> gui.game_control.commendations_controller.CommendationsController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.commendations_controller.CommendationsController - **DECLARES_METHOD** -> gui.game_control.commendations_controller.CommendationsController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.commendations_controller.CommendationsController - **DECLARES_METHOD** -> gui.game_control.commendations_controller.CommendationsController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.commendations_controller.CommendationsController - **DECLARES_METHOD** -> gui.game_control.commendations_controller.CommendationsController._updateLocalCache (Runtime class dictionary)