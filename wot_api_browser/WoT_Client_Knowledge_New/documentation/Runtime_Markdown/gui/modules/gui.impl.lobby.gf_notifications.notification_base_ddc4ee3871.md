# gui.impl.lobby.gf_notifications.notification_base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.gf_notifications.notification_base
- **Objects:** 43
- **Updated:** 2026-12-02 11:12:04

## Objects

### gui.impl.lobby.gf_notifications.notification_base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/gf_notifications/notification_base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "HidePopoverEvent", 
    "IPrbListener", 
    "NotificationBase", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "g_eventBus", 
    "g_playerEvents", 
    "getCache"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.HidePopoverEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HIDE_POPOVER", 
    "POPOVER_DESTROYED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.gf_notifications.notification_base.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.NotificationBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_NotificationBase__updatePrebattleControls", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_closeNotificationCenter", 
    "_finalize", 
    "_getEvents", 
    "_getPayload", 
    "_isPopUp", 
    "_linkageData", 
    "_onLoading", 
    "_update", 
    "linkageData"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.NotificationBase._NotificationBase__updatePrebattleControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.NotificationBase._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.NotificationBase._closeNotificationCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.NotificationBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.NotificationBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.NotificationBase._getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.NotificationBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.NotificationBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.NotificationBase.linkageData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.gf_notifications.notification_base.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.gf_notifications.notification_base.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.gf_notifications.notification_base.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.gf_notifications.notification_base.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.gf_notifications.notification_base.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.gf_notifications.notification_base.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.gf_notifications.notification_base.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.gf_notifications.notification_base.getCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- gui.impl.lobby.gf_notifications.notification_base.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.notification_base.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.notification_base.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.gf_notifications.notification_base.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.gf_notifications.notification_base.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.gf_notifications.notification_base.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.gf_notifications.notification_base.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.notification_base.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.gf_notifications.notification_base.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.gf_notifications.notification_base.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.gf_notifications.notification_base.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.gf_notifications.notification_base.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.gf_notifications.notification_base.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.gf_notifications.notification_base.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.gf_notifications.notification_base.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.gf_notifications.notification_base.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.gf_notifications.notification_base.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.gf_notifications.notification_base.NotificationBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.notification_base.NotificationBase - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.notification_base.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.NotificationBase - **DECLARES_PROPERTY** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.gf_notifications.notification_base.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.notification_base.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.notification_base.HidePopoverEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)