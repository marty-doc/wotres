# gui.game_control.badges_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.badges_controller
- **Objects:** 47
- **Updated:** 2026-12-02 11:05:12

## Objects

### gui.game_control.badges_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/badges_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AcyclicNotifier", 
    "BadgesController", 
    "BadgesSelector", 
    "Event", 
    "GLOBAL_FLAG", 
    "IBadgesController", 
    "IItemsCache", 
    "Notifiable", 
    "SystemMessages", 
    "absolute_import", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "g_clientUpdateManager", 
    "getTutorialGlobalStorage", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.AcyclicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onNotification"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.SimpleNotifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.AcyclicNotifier._onNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.AcyclicNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.badges_controller.BadgesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_BadgesController__badgesProcessing", 
    "_BadgesController__clear", 
    "_BadgesController__getTimer", 
    "_BadgesController__initCurrentBadges", 
    "_BadgesController__itemsCache", 
    "_BadgesController__selectOnClient", 
    "_BadgesController__selectOnServer", 
    "_BadgesController__timerUpdate", 
    "_BadgesController__updateBadges", 
    "fini", 
    "getPrefix", 
    "getSuffix", 
    "init", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyStarted", 
    "select"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBadgesController", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController._BadgesController__badgesProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.badges_controller.BadgesController._BadgesController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController._BadgesController__getTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_control.badges_controller.BadgesController._BadgesController__initCurrentBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController._BadgesController__selectOnClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController._BadgesController__selectOnServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController._BadgesController__timerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_control.badges_controller.BadgesController._BadgesController__updateBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController.getPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController.getSuffix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesController.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesSelector._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesSelector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.badges_controller.BadgesSelector._getMessagePrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesSelector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.BadgesSelector._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.BadgesSelector"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.badges_controller.GLOBAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BADGE_PAGE_HAS_NEW_SUFFIX_BADGE", 
    "COLLECTIBLE_VEHICLE_PREVIEW_ENABLED", 
    "DOGTAGS_ENABLED", 
    "HANGAR_VEH_POST_PROGRESSION_PURCHASABLE", 
    "HAVE_NEW_ANIMATED_DOGTAG", 
    "HAVE_NEW_BADGE", 
    "HAVE_NEW_SUFFIX_BADGE", 
    "LOBBY_MENU_ITEM_MANUAL", 
    "MAY_PAWN_PERSONAL_MISSION", 
    "RESEARCH_VEH_POST_PROGRESSION_PURCHASABLE", 
    "UNLOCKED_3D_CUSTOMIZATION", 
    "VEH_POST_PROGRESSION_ENABLED", 
    "VISITED_ACHIEVEMENTS_FROM_NOTIFICATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.IBadgesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getPrefix", 
    "getSuffix", 
    "onUpdated", 
    "select"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.IBadgesController.getPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.IBadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.IBadgesController.getSuffix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.IBadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.IBadgesController.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.IBadgesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.badges_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.badges_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.badges_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.badges_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.badges_controller.Notifiable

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.badges_controller.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.badges_controller.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.badges_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.badges_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.badges_controller.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.badges_controller.getTutorialGlobalStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.badges_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.game_control.badges_controller.AcyclicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications.SimpleNotifier (Runtime class __bases__)
- gui.game_control.badges_controller.AcyclicNotifier - **DECLARES_METHOD** -> gui.game_control.badges_controller.AcyclicNotifier._onNotification (Runtime class dictionary)
- gui.game_control.badges_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.badges_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.badges_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.badges_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.badges_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.badges_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.badges_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.badges_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.badges_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.badges_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.badges_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.badges_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.badges_controller.IBadgesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.badges_controller.IBadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.IBadgesController.getPrefix (Runtime class dictionary)
- gui.game_control.badges_controller.IBadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.IBadgesController.getSuffix (Runtime class dictionary)
- gui.game_control.badges_controller.IBadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.IBadgesController.select (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **INHERITS** -> skeletons.gui.game_control.IBadgesController (Runtime class __bases__)
- gui.game_control.badges_controller.BadgesController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController._BadgesController__initCurrentBadges (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController.fini (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController._BadgesController__clear (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController._BadgesController__selectOnClient (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController.getSuffix (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController._BadgesController__selectOnServer (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController._BadgesController__badgesProcessing (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController._BadgesController__updateBadges (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController._BadgesController__getTimer (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController.getPrefix (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController.init (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController.select (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController.onDisconnected (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesController._BadgesController__timerUpdate (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesSelector - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.game_control.badges_controller.BadgesSelector - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesSelector._request (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesSelector - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesSelector._getMessagePrefix (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesSelector - **DECLARES_METHOD** -> gui.game_control.badges_controller.BadgesSelector._errorHandler (Runtime class dictionary)
- gui.game_control.badges_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.badges_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.badges_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.badges_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.badges_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.badges_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.badges_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.badges_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.badges_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.badges_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.badges_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.badges_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.badges_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.badges_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.badges_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.badges_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.badges_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.badges_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.badges_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_control.badges_controller - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.game_control.badges_controller.GLOBAL_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)