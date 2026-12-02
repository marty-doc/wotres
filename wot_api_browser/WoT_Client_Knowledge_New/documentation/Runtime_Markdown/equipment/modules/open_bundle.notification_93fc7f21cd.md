# open_bundle.notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.notification
- **Objects:** 41
- **Updated:** 2026-12-02 11:22:23

## Objects

### open_bundle.notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/notification/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "GFNotificationTemplates", 
    "OpenBundleListener", 
    "OpenBundleReminderHandler", 
    "R", 
    "SpecialRewardsNotification", 
    "StartNotification", 
    "absolute_import", 
    "actions_handlers", 
    "decorators", 
    "listeners", 
    "registerGamefaceNotifications", 
    "registerNotificationsActionsHandlers", 
    "registerNotificationsListeners", 
    "registerOpenBundleNotifications"
  ]
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.notification.GFNotificationTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SPECIAL_REWARDS_NOTIFICATION", 
    "START_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.notification.OpenBundleListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_OpenBundleListener__ENTITY_ID", 
    "_OpenBundleListener__onStatusChanged", 
    "_OpenBundleListener__openBundle", 
    "_OpenBundleListener__pushEventNotification", 
    "_OpenBundleListener__pushReminderNotification", 
    "_OpenBundleListener__pushStartNotification", 
    "_OpenBundleListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.OpenBundleListener._OpenBundleListener__onStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.OpenBundleListener._OpenBundleListener__pushEventNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.OpenBundleListener._OpenBundleListener__pushReminderNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.OpenBundleListener._OpenBundleListener__pushStartNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.OpenBundleListener._OpenBundleListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.OpenBundleListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.OpenBundleListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.OpenBundleReminderHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.OpenBundleReminderHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.OpenBundleReminderHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.OpenBundleReminderHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.OpenBundleReminderHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.OpenBundleReminderHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.OpenBundleReminderHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication, Store and Purchases

### open_bundle.notification.SpecialRewardsNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_SpecialRewardsNotification__c11nService", 
    "_SpecialRewardsNotification__fillBonuses", 
    "_SpecialRewardsNotification__getAllRewards", 
    "_SpecialRewardsNotification__itemsCache", 
    "_SpecialRewardsNotification__onInventoryUpdate", 
    "_SpecialRewardsNotification__onShowReward", 
    "_SpecialRewardsNotification__openBundle", 
    "_SpecialRewardsNotification__selectVehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getCallbacks", 
    "_getEvents", 
    "_update", 
    "bundleID", 
    "cellRewards", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__fillBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__getAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__onShowReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases, Vehicles

### open_bundle.notification.SpecialRewardsNotification._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.notification.SpecialRewardsNotification._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Progression and Economy, Social Features and Communication

### open_bundle.notification.SpecialRewardsNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.notification.SpecialRewardsNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.notification.SpecialRewardsNotification.bundleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.notification.SpecialRewardsNotification.cellRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

**Additional Topics:** Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.notification.SpecialRewardsNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### open_bundle.notification.StartNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_StartNotification__onOpenBundle", 
    "_StartNotification__onSettingsChanged", 
    "_StartNotification__onStatusChanged", 
    "_StartNotification__openBundle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_update", 
    "bundleID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.notification.StartNotification._StartNotification__onOpenBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.StartNotification"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.notification.StartNotification._StartNotification__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.StartNotification"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

### open_bundle.notification.StartNotification._StartNotification__onStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.StartNotification"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.notification.StartNotification._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.StartNotification"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.notification.StartNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.StartNotification"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.StartNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.StartNotification"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.notification.StartNotification.bundleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.StartNotification"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.notification.StartNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.StartNotification"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.notification.registerGamefaceNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gamefaceNotifications)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.notification.registerNotificationsActionsHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handlersClasses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.registerNotificationsListeners

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (listenerClasses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.registerOpenBundleNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Store and Purchases

## Relationships

- open_bundle.notification.StartNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- open_bundle.notification.StartNotification - **DECLARES_METHOD** -> open_bundle.notification.StartNotification._update (Runtime class dictionary)
- open_bundle.notification.StartNotification - **DECLARES_METHOD** -> open_bundle.notification.StartNotification._StartNotification__onStatusChanged (Runtime class dictionary)
- open_bundle.notification.StartNotification - **DECLARES_METHOD** -> open_bundle.notification.StartNotification._canNavigate (Runtime class dictionary)
- open_bundle.notification.StartNotification - **DECLARES_METHOD** -> open_bundle.notification.StartNotification._StartNotification__onOpenBundle (Runtime class dictionary)
- open_bundle.notification.StartNotification - **DECLARES_PROPERTY** -> open_bundle.notification.StartNotification.viewModel (Runtime property descriptor)
- open_bundle.notification.StartNotification - **DECLARES_METHOD** -> open_bundle.notification.StartNotification._StartNotification__onSettingsChanged (Runtime class dictionary)
- open_bundle.notification.StartNotification - **DECLARES_METHOD** -> open_bundle.notification.StartNotification._getEvents (Runtime class dictionary)
- open_bundle.notification.StartNotification - **DECLARES_PROPERTY** -> open_bundle.notification.StartNotification.bundleID (Runtime property descriptor)
- open_bundle.notification.SpecialRewardsNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- open_bundle.notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.notification.SpecialRewardsNotification._update (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__onInventoryUpdate (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.notification.SpecialRewardsNotification._getCallbacks (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification - **DECLARES_PROPERTY** -> open_bundle.notification.SpecialRewardsNotification.viewModel (Runtime property descriptor)
- open_bundle.notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__fillBonuses (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.notification.SpecialRewardsNotification._getEvents (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__selectVehicle (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__onShowReward (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.notification.SpecialRewardsNotification._canNavigate (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification - **DECLARES_PROPERTY** -> open_bundle.notification.SpecialRewardsNotification.cellRewards (Runtime property descriptor)
- open_bundle.notification.SpecialRewardsNotification - **DECLARES_METHOD** -> open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__getAllRewards (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification - **DECLARES_PROPERTY** -> open_bundle.notification.SpecialRewardsNotification.bundleID (Runtime property descriptor)
- open_bundle.notification.OpenBundleListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- open_bundle.notification.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.OpenBundleListener._OpenBundleListener__pushEventNotification (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.OpenBundleListener._OpenBundleListener__pushStartNotification (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.OpenBundleListener.stop (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.OpenBundleListener._OpenBundleListener__pushReminderNotification (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.OpenBundleListener._OpenBundleListener__onStatusChanged (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.OpenBundleListener.start (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.OpenBundleListener._OpenBundleListener__tryNotify (Runtime class dictionary)
- open_bundle.notification.GFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.notification - **IMPORTS** -> open_bundle.notification.listeners (Runtime module namespace reference)
- open_bundle.notification - **IMPORTS** -> open_bundle.notification.actions_handlers (Runtime module namespace reference)
- open_bundle.notification.OpenBundleReminderHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- open_bundle.notification.OpenBundleReminderHandler - **DECLARES_METHOD** -> open_bundle.notification.OpenBundleReminderHandler.doAction (Runtime class dictionary)
- open_bundle.notification.OpenBundleReminderHandler - **DECLARES_METHOD** -> open_bundle.notification.OpenBundleReminderHandler.getActions (Runtime class dictionary)
- open_bundle.notification.OpenBundleReminderHandler - **DECLARES_METHOD** -> open_bundle.notification.OpenBundleReminderHandler.getNotType (Runtime class dictionary)
- open_bundle.notification - **IMPORTS** -> open_bundle.notification.decorators (Runtime module namespace reference)