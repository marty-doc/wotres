# holiday_ops.gui.game_control.friend_service_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/holiday_ops.gui.game_control.friend_service_controller
- **Objects:** 234
- **Updated:** 2026-12-02 11:18:31

## Objects

### holiday_ops.gui.game_control.friend_service_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "BestFriendFields", 
    "BestFriendStatus", 
    "BestFriendsDataKeys", 
    "CONFIG_NAME", 
    "CONST_CONTAINER", 
    "DeleteBestFriendCtx", 
    "Event", 
    "FriendHangarDataKeys", 
    "FriendListCtx", 
    "FriendListDataKeys", 
    "FriendServiceController", 
    "FriendStateCtx", 
    "FriendsDataKeys", 
    "GatherFriendsResourcesCtx", 
    "GeneralConsts", 
    "HolidayOpsSoundsManager", 
    "HolidayOpsSysMessages", 
    "IFriendServiceController", 
    "IGlobalListener", 
    "ILobbyContext", 
    "IWebController", 
    "MessengerStorageDescriptor", 
    "NotificationPriorityLevel", 
    "OrderedDict", 
    "PutBestFriendCtx", 
    "R", 
    "SystemMessages", 
    "UsersStorage", 
    "_STATE_TRANSITION_SYS_MESSAGES", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "copy", 
    "dependency", 
    "getHOGeneralConfig", 
    "getHOResourceCollectingConfig", 
    "itervalues", 
    "logging", 
    "time_utils", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.BestFriendFields

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "friendID", 
    "friendName", 
    "isExtra", 
    "resourceCount", 
    "state", 
    "viewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.BestFriendStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "allCollected", 
    "error", 
    "friend", 
    "noFriends"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.BestFriendsDataKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IS_REMOVED", 
    "RESOURCES_COOLDOWN", 
    "SPA_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.CONFIG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.DeleteBestFriendCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.friends_service.contexts._SpaIdCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.DeleteBestFriendCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.DeleteBestFriendCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.friend_service_controller.FriendHangarDataKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ATM_LEVEL", 
    "ATM_POINTS", 
    "CUSTOMIZATION_OBJECTS", 
    "HANGAR_NAME", 
    "RESOURCES", 
    "RESOURCES_COOLDOWN", 
    "TOKENS", 
    "TOY_SLOTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendListCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.friends_service.contexts._FriendServiceCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendListCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendListCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.friend_service_controller.FriendListDataKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BEST_FRIENDS_MAX_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_FriendServiceController__clear", 
    "_FriendServiceController__clearFriendList", 
    "_FriendServiceController__doLeaveFriendHangar", 
    "_FriendServiceController__lobbyContext", 
    "_FriendServiceController__onServerSettingsChange", 
    "_FriendServiceController__showErrorSystemMessage", 
    "_FriendServiceController__showFriendsUnavailableSystemMessage", 
    "_FriendServiceController__showSwitchOffSystemMessage", 
    "_FriendServiceController__updateBestFriends", 
    "_FriendServiceController__updateFriendHangarState", 
    "_FriendServiceController__updateFriends", 
    "_FriendServiceController__updateSpaID", 
    "_FriendServiceController__updateState", 
    "_FriendServiceController__webController", 
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "fini", 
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
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "preLeaveFriendHangar", 
    "updateFriendList", 
    "usersStorage"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.IFriendServiceController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__clearFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__doLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__showErrorSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__showFriendsUnavailableSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__showSwitchOffSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateBestFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateFriendHangarState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateSpaID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.friends_service.contexts._SpaIdCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.FriendStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendStateCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.friend_service_controller.FriendsDataKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ATM_LEVEL", 
    "ATM_POINTS", 
    "HANGAR_NAME", 
    "HANGAR_VISITS", 
    "HANGAR_VISITS_BY_FRIEND", 
    "NAME", 
    "RESOURCES_GATHERED_BY_FRIEND", 
    "SPA_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.GatherFriendsResourcesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.friends_service.contexts._SpaIdCtx"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.GatherFriendsResourcesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.GatherFriendsResourcesCtx"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.friend_service_controller.GeneralConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ATMOSPHERE_LEVEL_LIMITS", 
    "CONFIG_NAME", 
    "EVENT_END_TIME", 
    "EVENT_START_TIME", 
    "FRIEND_SERVICE_ENABLED", 
    "FRIEND_SERVICE_REQUEST_DELAY", 
    "HANGAR_NAME_REROLL_TOKEN", 
    "HANGAR_NAME_SET_TOKEN", 
    "MAX_NAME_DESCRIPTION_ID", 
    "MAX_NAME_TITLE_ID", 
    "RESOURCE_CONVERTER_COEFFICIENTS", 
    "SURPRISE_TOKEN", 
    "TOKEN_EXPIRY_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_HolidayOpsSoundsManager__getCustomStateGroup", 
    "_HolidayOpsSoundsManager__getValueByKey", 
    "_HolidayOpsSoundsManager__playEvent", 
    "_hoController", 
    "clear", 
    "onEnterView", 
    "onExitView", 
    "playEvent", 
    "setEnterViewState", 
    "setFriendHangarState", 
    "setGiftMachineAnimState", 
    "setGiftMachineState", 
    "setHangarFilteredState", 
    "setHangarPlaceFriends", 
    "setOverlayState", 
    "setRTPC", 
    "setState", 
    "setSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.onEnterView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.onExitView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setEnterViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setFriendHangarState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setGiftMachineAnimState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setGiftMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isShop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setHangarFilteredState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setHangarPlaceFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setOverlayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, group, switch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

HolidayOpsSysMessages(keyText, priority, type)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "keyText", 
    "priority", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new HolidayOpsSysMessages object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new HolidayOpsSysMessages object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages.keyText

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages.priority

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IGlobalListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.friend_service_controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.friend_service_controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.friend_service_controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface, Python API and Object Model

### holiday_ops.gui.game_control.friend_service_controller.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.MessengerStorageDescriptor"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface, Python API and Object Model

### holiday_ops.gui.game_control.friend_service_controller.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.friend_service_controller.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.NotificationPriorityLevel"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.PutBestFriendCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.friends_service.contexts._SpaIdCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.PutBestFriendCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.PutBestFriendCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.friend_service_controller.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.getHOGeneralConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.getHOResourceCollectingConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.friend_service_controller.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

## Relationships

- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.invalidate (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.addListener (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.getAccountProfile (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.requestUsers (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.getClanCommonData (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.stop (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.getClanDbID (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.isLoggedOn (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.sendRequest (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.login (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.removeListener (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.getLimits (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.isAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.getClanDossier (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.resyncLogin (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.getWebRequester (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.isStarted (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.start (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.init (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.changeState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.getStateID (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.onStateUpdated (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.keys (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.iteritems (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.update (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.pop (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.move_to_end (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.popitem (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.copy (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.iterkeys (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.fromkeys (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.setdefault (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.items (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.values (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.OrderedDict.itervalues (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages._make (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages.keyText (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages.priority (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages._replace (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages._asdict (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages.type (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller.PutBestFriendCtx - **INHERITS** -> gui.wgcg.friends_service.contexts._SpaIdCtx (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.PutBestFriendCtx - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.PutBestFriendCtx.getRequestType (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller.GeneralConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendListDataKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.DeleteBestFriendCtx - **INHERITS** -> gui.wgcg.friends_service.contexts._SpaIdCtx (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.DeleteBestFriendCtx - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.DeleteBestFriendCtx.getRequestType (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.BestFriendsDataKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendStateCtx - **INHERITS** -> gui.wgcg.friends_service.contexts._SpaIdCtx (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendStateCtx - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendStateCtx.getRequestType (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **INHERITS** -> holiday_ops.skeletons.game_control.IFriendServiceController (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__doLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__showFriendsUnavailableSystemMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateBestFriends (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__showSwitchOffSystemMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__clearFriendList (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__onServerSettingsChange (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateSpaID (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__showErrorSystemMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateFriends (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__clear (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendListCtx - **INHERITS** -> gui.wgcg.friends_service.contexts._FriendServiceCtx (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendListCtx - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.FriendListCtx.getRequestType (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.MessengerStorageDescriptor - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.MessengerStorageDescriptor.get (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.getIterator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.hasValue (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.ALL (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.hasKey (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getEmptyGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.reduce (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.all (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getGroupsDict (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getUser (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.removeUser (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.isGroupEmpty (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getCount (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage._getServerRevKey (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.removeTags (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.markAsBreaker (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getOpenedGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.setOpenedGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.setUser (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.setClanMembersList (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.clearBreakers (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.isClanMember (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getUserGuiType (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage._getCachedData (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage._setCachedData (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.addUser (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getList (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.switch (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.isGroupExists (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.UsersStorage.addEmptyGroup (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.BestFriendStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.game_control.friend_service_controller.GatherFriendsResourcesCtx - **INHERITS** -> gui.wgcg.friends_service.contexts._SpaIdCtx (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.GatherFriendsResourcesCtx - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.GatherFriendsResourcesCtx.getRequestType (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.BestFriendFields - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller.FriendsDataKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.NotificationPriorityLevel - **DECLARES_METHOD** -> holiday_ops.gui.game_control.friend_service_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendHangarDataKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller - **IMPORTS** -> wg_async (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller - **IMPORTS** -> Event (Runtime module namespace reference)