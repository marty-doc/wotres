# gui.game_control.events_notifications

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.events_notifications
- **Objects:** 21
- **Updated:** 2026-12-02 11:05:17

## Objects

### gui.game_control.events_notifications

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/events_notifications.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "EventNotification", 
    "EventsNotificationsController", 
    "IEventsNotificationsController", 
    "absolute_import", 
    "g_playerEvents", 
    "getLocalizedData", 
    "lfilter", 
    "lmap", 
    "map", 
    "namedtuple"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.EventNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "default", 
    "make"
  ], 
  "bases": [
    "gui.game_control.events_notifications.EventNotification"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.EventNotification.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.events_notifications.EventNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.EventNotification.make

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.events_notifications.EventNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.EventsNotificationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_EventsNotificationsController__onEventNotification", 
    "_EventsNotificationsController__stop", 
    "fini", 
    "getEventsNotifications", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited"
  ], 
  "bases": [
    "skeletons.gui.game_control.IEventsNotificationsController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.EventsNotificationsController._EventsNotificationsController__onEventNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.events_notifications.EventsNotificationsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.EventsNotificationsController._EventsNotificationsController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.events_notifications.EventsNotificationsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.EventsNotificationsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.events_notifications.EventsNotificationsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.EventsNotificationsController.getEventsNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.events_notifications.EventsNotificationsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.EventsNotificationsController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.events_notifications.EventsNotificationsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.EventsNotificationsController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.events_notifications.EventsNotificationsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.EventsNotificationsController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.events_notifications.EventsNotificationsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.IEventsNotificationsController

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

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.IEventsNotificationsController.getEventsNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.events_notifications.IEventsNotificationsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.g_playerEvents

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

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.getLocalizedData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.events_notifications.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Maps and Environment

### gui.game_control.events_notifications.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Maps and Environment, Social Features and Communication

### gui.game_control.events_notifications.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.events_notifications.map"
}

**Additional Topics:** Events and Handlers, User Interface, Maps and Environment, Social Features and Communication

### gui.game_control.events_notifications.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

## Relationships

- gui.game_control.events_notifications.IEventsNotificationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.events_notifications.IEventsNotificationsController - **DECLARES_METHOD** -> gui.game_control.events_notifications.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- gui.game_control.events_notifications.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.events_notifications.map - **DECLARES_METHOD** -> gui.game_control.events_notifications.map.next (Runtime class dictionary)
- gui.game_control.events_notifications.EventsNotificationsController - **INHERITS** -> skeletons.gui.game_control.IEventsNotificationsController (Runtime class __bases__)
- gui.game_control.events_notifications.EventsNotificationsController - **DECLARES_METHOD** -> gui.game_control.events_notifications.EventsNotificationsController._EventsNotificationsController__stop (Runtime class dictionary)
- gui.game_control.events_notifications.EventsNotificationsController - **DECLARES_METHOD** -> gui.game_control.events_notifications.EventsNotificationsController.fini (Runtime class dictionary)
- gui.game_control.events_notifications.EventsNotificationsController - **DECLARES_METHOD** -> gui.game_control.events_notifications.EventsNotificationsController._EventsNotificationsController__onEventNotification (Runtime class dictionary)
- gui.game_control.events_notifications.EventsNotificationsController - **DECLARES_METHOD** -> gui.game_control.events_notifications.EventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- gui.game_control.events_notifications.EventsNotificationsController - **DECLARES_METHOD** -> gui.game_control.events_notifications.EventsNotificationsController.onDisconnected (Runtime class dictionary)
- gui.game_control.events_notifications.EventsNotificationsController - **DECLARES_METHOD** -> gui.game_control.events_notifications.EventsNotificationsController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.events_notifications.EventsNotificationsController - **DECLARES_METHOD** -> gui.game_control.events_notifications.EventsNotificationsController.onLobbyInited (Runtime class dictionary)
- gui.game_control.events_notifications - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.events_notifications.EventNotification - **INHERITS** -> gui.game_control.events_notifications.EventNotification (Runtime class __bases__)
- gui.game_control.events_notifications.EventNotification - **DECLARES_METHOD** -> gui.game_control.events_notifications.EventNotification.default (Runtime class dictionary)
- gui.game_control.events_notifications.EventNotification - **DECLARES_METHOD** -> gui.game_control.events_notifications.EventNotification.make (Runtime class dictionary)
- gui.game_control.events_notifications - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_control.events_notifications - **IMPORTS** -> BigWorld (Runtime module namespace reference)