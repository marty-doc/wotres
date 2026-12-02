# one_time_gift.gui.shared.lock_overlays

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.shared.lock_overlays
- **Objects:** 35
- **Updated:** 2026-12-02 11:22:15

## Objects

### one_time_gift.gui.shared.lock_overlays

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/shared/lock_overlays.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "EliteWindow", 
    "IAchievements20EarningController", 
    "INotificationWindowController", 
    "ISteamCompletionController", 
    "NotificationsLockedView", 
    "OTG_LOCK_SOURCE_NAME", 
    "_oneTimeGiftBlockEliteWindowsPredicate", 
    "absolute_import", 
    "areNotificationsLockedByOTG", 
    "dependency", 
    "g_messengerEvents", 
    "lockAchievementsEarning", 
    "lockEliteWindows", 
    "lockNotificationManager", 
    "lockSteamShade"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.shared.lock_overlays.EliteWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "pause", 
    "resume"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController.pause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController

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

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Matchmaker and Matchmaking, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isAddEmailOverlayShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.lock_overlays.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.lock_overlays.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isLockNotificationManagerNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.lock_overlays.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isSteamAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.lock_overlays.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.setAddEmailOverlayShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.shared.lock_overlays.NotificationsLockedView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_finalize", 
    "_onLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.NotificationsLockedView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.NotificationsLockedView"
}

**Additional Topics:** User Interface, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.NotificationsLockedView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.NotificationsLockedView"
}

**Additional Topics:** User Interface, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.OTG_LOCK_SOURCE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_logic

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### one_time_gift.gui.shared.lock_overlays._oneTimeGiftBlockEliteWindowsPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.lock_overlays.areNotificationsLockedByOTG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.lockAchievementsEarning

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.shared.lock_overlays.lockEliteWindows

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.lock_overlays.lockNotificationManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### one_time_gift.gui.shared.lock_overlays.lockSteamShade

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- one_time_gift.gui.shared.lock_overlays.NotificationsLockedView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.lock_overlays.NotificationsLockedView - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.NotificationsLockedView._finalize (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.NotificationsLockedView - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.NotificationsLockedView._onLoading (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- one_time_gift.gui.shared.lock_overlays - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController.pause (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController.resume (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.EliteWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.INotificationWindowController.releasePostponed (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.INotificationWindowController.lock (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.INotificationWindowController.clear (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.INotificationWindowController.isExecuting (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.INotificationWindowController.hasLock (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.lock_overlays.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.INotificationWindowController.unlock (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.INotificationWindowController.append (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.lock_overlays.INotificationWindowController.postponedCount (Runtime property descriptor)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.INotificationWindowController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.INotificationWindowController.postponeActive (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.lock_overlays.INotificationWindowController.hasWindow (Runtime class dictionary)