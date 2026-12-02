# gui.impl.pub.notification_window_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub.notification_window_controller
- **Objects:** 90
- **Updated:** 2026-12-02 11:14:16

## Objects

### gui.impl.pub.notification_window_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/notification_window_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventsHandler", 
    "IGlobalListener", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "LobbySimpleEvent", 
    "NotificationWindowController", 
    "WindowLayer", 
    "WindowNotificationCommand", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "logging", 
    "safeExecute", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_window_controller.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.pub.notification_window_controller.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.pub.notification_window_controller.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.pub.notification_window_controller.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.pub.notification_window_controller.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_window_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.impl.pub.notification_window_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.impl.pub.notification_window_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_window_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_window_controller.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.pub.notification_window_controller.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Localization and Text

### gui.impl.pub.notification_window_controller.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### gui.impl.pub.notification_window_controller.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.pub.notification_window_controller.INotificationWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Social Features and Communication

### gui.impl.pub.notification_window_controller.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.LobbySimpleEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_RESULTS_POSTED", 
    "BATTLE_RESULTS_PROCESSED", 
    "BATTLE_RESULTS_SHOW_QUEST", 
    "CHANGE_SOUND_ENVIRONMENT", 
    "CLOSE_HELPLAYOUT", 
    "EVENTS_UPDATED", 
    "HIDE_HANGAR", 
    "NOTIFY_CURSOR_DRAGGING", 
    "NOTIFY_CURSOR_OVER_3DSCENE", 
    "NOTIFY_SPACE_MOVED", 
    "PREMIUM_BOUGHT", 
    "PREMIUM_XP_BONUS_CHANGED", 
    "SHOW_HELPLAYOUT", 
    "UPDATE_TANK_PARAMS", 
    "VEHICLE_PREVIEW_HIDDEN", 
    "WAITING_HIDDEN", 
    "WAITING_SHOWN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_NotificationWindowController__clearCallback", 
    "_NotificationWindowController__destroyCurrentWindow", 
    "_NotificationWindowController__discardNonPersistentCommands", 
    "_NotificationWindowController__gui", 
    "_NotificationWindowController__notifyWithPostponedQueueCount", 
    "_NotificationWindowController__onAccountShowGUI", 
    "_NotificationWindowController__onBattleResultsProcessed", 
    "_NotificationWindowController__onWaitingHidden", 
    "_NotificationWindowController__onWaitingShown", 
    "_NotificationWindowController__onWindowStatusChanged", 
    "_NotificationWindowController__overlappingWindowsPredicate", 
    "_NotificationWindowController__processNext", 
    "_NotificationWindowController__processNextCallback", 
    "_NotificationWindowController__removeSameInstance", 
    "_NotificationWindowController__tryProcess", 
    "_NotificationWindowController__updateEnabled", 
    "_getEvents", 
    "_getListeners", 
    "activeQueueLength", 
    "append", 
    "clear", 
    "fini", 
    "hasLock", 
    "hasWindow", 
    "init", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "onAvatarBecomePlayer", 
    "onDequeued", 
    "onDisconnected", 
    "onEnqueued", 
    "onLobbyInited", 
    "onPlayerStateChanged", 
    "onPrbEntitySwitched", 
    "onUnitFlagsChanged", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.impl.INotificationWindowController", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__clearCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__destroyCurrentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__discardNonPersistentCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__notifyWithPostponedQueueCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onBattleResultsProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onWaitingHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onWaitingShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__overlappingWindowsPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__processNext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__processNextCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__removeSameInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__tryProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__updateEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.NotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.WindowNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.WindowNotificationCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.WindowNotificationCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.WindowNotificationCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_window_controller.WindowNotificationCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_window_controller.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.impl.pub.notification_window_controller._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### gui.impl.pub.notification_window_controller.g_playerEvents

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_window_controller.safeExecute

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

## Relationships

- gui.impl.pub.notification_window_controller.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.EventsHandler - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.EventsHandler - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.EventsHandler - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.EventsHandler - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.EventsHandler - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.EventsHandler - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **INHERITS** -> skeletons.gui.impl.INotificationWindowController (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._getListeners (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onAccountShowGUI (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.lock (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.isExecuting (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.fini (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.unlock (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__notifyWithPostponedQueueCount (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onWaitingHidden (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.NotificationWindowController.postponedCount (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__removeSameInstance (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__processNextCallback (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.append (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__discardNonPersistentCommands (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__updateEnabled (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onBattleResultsProcessed (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.isEnabled (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.NotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.init (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.onPlayerStateChanged (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onWaitingShown (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__destroyCurrentWindow (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.onEnqueued (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.onUnitFlagsChanged (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.hasLock (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.onDisconnected (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.onLobbyInited (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__clearCallback (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.hasWindow (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.clear (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__overlappingWindowsPredicate (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._getEvents (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__processNext (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__tryProcess (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.postponeActive (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.NotificationWindowController.onDequeued (Runtime class dictionary)
- gui.impl.pub.notification_window_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.pub.notification_window_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.INotificationWindowController.lock (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.INotificationWindowController.clear (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.INotificationWindowController.unlock (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.INotificationWindowController.append (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGlobalListener - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.IGlobalListener - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.IGlobalListener - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.IGlobalListener - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.WindowNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.WindowNotificationCommand.execute (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.WindowNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.WindowNotificationCommand.init (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.WindowNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.WindowNotificationCommand.fini (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.WindowNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.WindowNotificationCommand.getWindow (Runtime class dictionary)
- gui.impl.pub.notification_window_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.notification_window_controller.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.IGuiLoader - **DECLARES_METHOD** -> gui.impl.pub.notification_window_controller.IGuiLoader.init (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.notification_window_controller.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.pub.notification_window_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.pub.notification_window_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.pub.notification_window_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.pub.notification_window_controller.LobbySimpleEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.pub.notification_window_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.impl.pub.notification_window_controller.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)