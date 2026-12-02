# holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder
- **Objects:** 42
- **Updated:** 2026-12-02 11:19:17

## Objects

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_sack_owner_reminder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "HONotification", 
    "HOObjects", 
    "HOSackOwnerReminder", 
    "HoSackOwnerReminderModel", 
    "IFriendServiceController", 
    "absolute_import", 
    "dependency", 
    "events_constants", 
    "g_eventBus", 
    "isAcceptableState"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_HONotification__friendController", 
    "_HONotification__hangarSwitchController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowStyle", 
    "_finalize", 
    "_gfNotificationController", 
    "_hoController", 
    "_navigateToNy", 
    "_onLoading", 
    "_showStylePreview", 
    "_update", 
    "currentHangarAcceptable"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification._canShowStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification"
}

**Additional Topics:** Vehicle Customization, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification._navigateToNy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification._showStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification"
}

**Additional Topics:** User Interface, Vehicle Customization, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification.currentHangarAcceptable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_HOSackOwnerReminder__friendController", 
    "_HOSackOwnerReminder__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder._HOSackOwnerReminder__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getIsButtonDisabled", 
    "onClick", 
    "setIsButtonDisabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel.getIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel.setIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.isAcceptableState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbEntity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOObjects - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel.getIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HoSackOwnerReminderModel.setIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification.currentHangarAcceptable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification._showStylePreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification._navigateToNy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HONotification._canShowStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder._HOSackOwnerReminder__onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder._canNavigate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_owner_reminder.HOSackOwnerReminder._getEvents (Runtime class dictionary)