# holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder
- **Objects:** 113
- **Updated:** 2026-12-02 11:19:17

## Objects

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_resources_reminder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "FriendsState", 
    "HONotification", 
    "HOObjects", 
    "HOResourcesReminder", 
    "HOWidgetTopMenu", 
    "HoResourcesReminderModel", 
    "HolidayOpsNavigation", 
    "IFriendServiceController", 
    "ViewStatus", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "events_constants", 
    "g_eventBus", 
    "isAcceptableState", 
    "reminderReverseMapper", 
    "reminderType", 
    "unicode"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getBackNavigationDescription"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin", 
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification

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

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._canShowStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._navigateToNy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._showStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicle Customization, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification.currentHangarAcceptable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification"
}

**Additional Topics:** Resources and Configuration, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOObjects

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

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_HOResourcesReminder__enterFriendHangar", 
    "_HOResourcesReminder__friendsService", 
    "_HOResourcesReminder__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_navigateToNy", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._HOResourcesReminder__enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._HOResourcesReminder__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._navigateToNy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOWidgetTopMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getFriendName", 
    "getIsButtonDisabled", 
    "getIsExtra", 
    "getResourcesCount", 
    "getViewType", 
    "onClick", 
    "setFriendName", 
    "setIsButtonDisabled", 
    "setIsExtra", 
    "setResourcesCount", 
    "setViewType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getIsExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getResourcesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setIsExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setResourcesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.closeMainViewInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation"
}

**Additional Topics:** User Interface, Resources and Configuration, Platform and System Integration, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.getCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.getCurrentObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.getNavigationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.onVSEObjectChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.setCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.setObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController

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

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.ViewStatus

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

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface, Platform and System Integration, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.isAcceptableState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbEntity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.reminderType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FINDFRIENDS", 
    "FRIENDS", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.reminderType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.reminderType"
}

**Additional Topics:** Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> string or unicode

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> string or unicode

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.endswith(suffix[, start[, end]]) -> bool

Return True if S ends with the specified suffix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.find(sub [,start [,end]]) -> int

Return the lowest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. upper- and titlecase characters may only
follow uncased characters and lowercase characters only cased ones.
Return False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rfind(sub [,start [,end]]) -> int

Return the highest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string, starting at the end of the string and
working to the front.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are
removed from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.startswith(prefix[, start[, end]]) -> bool

Return True if S starts with the specified prefix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table) -> unicode

Return a copy of the string S, where all characters have been mapped
through the given translation table, which must be a mapping of
Unicode ordinals to Unicode ordinals, Unicode strings or None.
Unmapped characters are left untouched. Characters mapped to None
are deleted.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Social Features and Communication

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification.currentHangarAcceptable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._showStylePreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._navigateToNy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._canShowStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOObjects - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOWidgetTopMenu - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.upper (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isnumeric (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.startswith (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.lstrip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.rpartition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isdigit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.endswith (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.splitlines (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.expandtabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.strip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.ljust (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isdecimal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.rjust (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isalnum (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.rindex (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.capitalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.format (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.find (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.decode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isalpha (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.split (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.rstrip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode._formatter_parser (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.translate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.istitle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.index (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.swapcase (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.islower (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.zfill (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.rsplit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.encode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.count (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.lower (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.join (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.center (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.partition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.rfind (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isspace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode._formatter_field_name_split (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.title (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode.isupper (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._HOResourcesReminder__enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._canNavigate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._HOResourcesReminder__onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._navigateToNy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.onVSEObjectChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setIsExtra (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getResourcesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getIsExtra (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getViewType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setViewType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setResourcesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.reminderType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.reminderType - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.reminderType._member_type_ (Runtime class dictionary)