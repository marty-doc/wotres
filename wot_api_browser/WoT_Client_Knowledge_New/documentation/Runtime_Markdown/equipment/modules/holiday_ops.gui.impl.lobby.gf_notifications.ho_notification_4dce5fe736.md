# holiday_ops.gui.impl.lobby.gf_notifications.ho_notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.gf_notifications.ho_notification
- **Objects:** 114
- **Updated:** 2026-12-02 11:19:16

## Objects

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DEFAULT_HANGAR_SCENE", 
    "FUNCTIONAL_FLAG", 
    "HONotification", 
    "IFriendServiceController", 
    "IGFNotificationsController", 
    "IHangarSpaceSwitchController", 
    "IHolidayOpsController", 
    "IPrbListener", 
    "NotificationBase", 
    "_isRandomPrbActive", 
    "absolute_import", 
    "createNavigationAction", 
    "createStylePreviewAction", 
    "dependency", 
    "g_currentPreviewVehicle"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.DEFAULT_HANGAR_SCENE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

DEFAULT

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._canShowStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

**Additional Topics:** Vehicle Customization, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._navigateToNy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._showStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

**Additional Topics:** User Interface, Vehicle Customization, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification.currentHangarAcceptable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IGFNotificationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onBattleQueueStateUpdated", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IGFNotificationsController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IGFNotificationsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController.hangarSpaceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController.lockHangarOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Entities and Components, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_NotificationBase__updatePrebattleControls", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_closeNotificationCenter", 
    "_finalize", 
    "_getEvents", 
    "_getPayload", 
    "_isPopUp", 
    "_linkageData", 
    "_onLoading", 
    "_update", 
    "linkageData"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._closeNotificationCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase.linkageData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification._isRandomPrbActive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbEntity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.createNavigationAction

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.createStylePreviewAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (style)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IGFNotificationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IGFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IGFNotificationsController.selectRandomBattle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.stopPrbListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.prbEntity (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.prbDispatcher (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.startPrbListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._canNavigate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase.linkageData (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._getPayload (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification.currentHangarAcceptable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._showStylePreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._navigateToNy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._canShowStyle (Runtime class dictionary)