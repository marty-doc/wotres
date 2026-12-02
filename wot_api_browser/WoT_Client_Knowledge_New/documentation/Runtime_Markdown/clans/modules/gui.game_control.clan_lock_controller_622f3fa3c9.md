# gui.game_control.clan_lock_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.game_control.clan_lock_controller
- **Objects:** 32
- **Updated:** 2026-12-02 11:05:14

## Objects

### gui.game_control.clan_lock_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/clan_lock_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CLAN_LOCK", 
    "ClanLockController", 
    "Event", 
    "IClanLockController", 
    "IItemsCache", 
    "Notifiable", 
    "PeriodicNotifier", 
    "_UPDATE_LOCKS_PERIOD", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "iteritems"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.CLAN_LOCK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.ClanLockController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ClanLockController__notificationStartStop", 
    "_ClanLockController__stop", 
    "_ClanLockController__updateGlobalLocks", 
    "_ClanLockController__updateVehicleLocks", 
    "fini", 
    "init", 
    "itemsCache", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyStarted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IClanLockController", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__notificationStartStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__updateGlobalLocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, locks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__updateVehicleLocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, locks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.clan_lock_controller.ClanLockController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.ClanLockController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.ClanLockController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.ClanLockController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.ClanLockController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.IClanLockController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onClanLockUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.IItemsCache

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.clan_lock_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_lock_controller.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_lock_controller.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.Notifiable"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_lock_controller.PeriodicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_control.clan_lock_controller.PeriodicNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.clan_lock_controller.PeriodicNotifier"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.clan_lock_controller._UPDATE_LOCKS_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.clan_lock_controller.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.game_control.clan_lock_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_lock_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.clan_lock_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.clan_lock_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.clan_lock_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.clan_lock_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController - **INHERITS** -> skeletons.gui.game_control.IClanLockController (Runtime class __bases__)
- gui.game_control.clan_lock_controller.ClanLockController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.clan_lock_controller.ClanLockController - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__updateGlobalLocks (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.ClanLockController.fini (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__updateVehicleLocks (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.ClanLockController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__notificationStartStop (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__stop (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.ClanLockController.init (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.ClanLockController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.ClanLockController.onDisconnected (Runtime class dictionary)
- gui.game_control.clan_lock_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.clan_lock_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.clan_lock_controller.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.clan_lock_controller.PeriodicNotifier - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.clan_lock_controller.IClanLockController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.clan_lock_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.clan_lock_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.clan_lock_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.clan_lock_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.clan_lock_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.clan_lock_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.clan_lock_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.clan_lock_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.clan_lock_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.clan_lock_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.clan_lock_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.clan_lock_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.clan_lock_controller - **IMPORTS** -> Event (Runtime module namespace reference)