# holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed
- **Objects:** 41
- **Updated:** 2026-12-02 11:19:18

## Objects

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/sack_owner_mission_completed.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "HONotification", 
    "HoSackOwnerMissionCompletedModel", 
    "IFriendServiceController", 
    "SackOwnerMissionCompleted", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification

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

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification._canShowStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification"
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification._navigateToNy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification._showStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification"
}

**Additional Topics:** User Interface, Vehicle Customization, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification.currentHangarAcceptable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBundleLevel", 
    "getMissionsCompleted", 
    "getMissionsTotal", 
    "setBundleLevel", 
    "setMissionsCompleted", 
    "setMissionsTotal"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel.getBundleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel.getMissionsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel.getMissionsTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel.setBundleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel.setMissionsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel.setMissionsTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController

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

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.SackOwnerMissionCompleted

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SackOwnerMissionCompleted__friendController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.SackOwnerMissionCompleted._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.SackOwnerMissionCompleted"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.SackOwnerMissionCompleted.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.SackOwnerMissionCompleted"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Social Features and Communication

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel.setMissionsCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel.getMissionsCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel.setBundleLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel.setMissionsTotal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel.getBundleLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HoSackOwnerMissionCompletedModel.getMissionsTotal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.SackOwnerMissionCompleted - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.SackOwnerMissionCompleted - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.SackOwnerMissionCompleted._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.SackOwnerMissionCompleted - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.SackOwnerMissionCompleted.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification.currentHangarAcceptable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification._showStylePreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification._navigateToNy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.sack_owner_mission_completed.HONotification._canShowStyle (Runtime class dictionary)