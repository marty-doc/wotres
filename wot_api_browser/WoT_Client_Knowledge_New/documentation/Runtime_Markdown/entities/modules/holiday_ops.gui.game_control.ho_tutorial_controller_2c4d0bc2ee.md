# holiday_ops.gui.game_control.ho_tutorial_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/holiday_ops.gui.game_control.ho_tutorial_controller
- **Objects:** 264
- **Updated:** 2026-12-02 11:18:34

## Objects

### holiday_ops.gui.game_control.ho_tutorial_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_tutorial_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "Event", 
    "EventManager", 
    "HOObjects", 
    "HO_TUTORIAL_NOTIFICATION_LOCK_KEY", 
    "HolidayOpsNavigation", 
    "HolidayOpsSoundEvents", 
    "HolidayOpsSoundsManager", 
    "HolidayOpsTutorialController", 
    "IGuiLoader", 
    "IHangarSpace", 
    "IHolidayOpsController", 
    "IHolidayOpsTutorialController", 
    "IItemsCache", 
    "IOverlayController", 
    "ISettingsCore", 
    "IStoryModeController", 
    "NewYearStorageKeys", 
    "TypeView", 
    "_INTRO_CAMERAS", 
    "_INTRO_CAMERA_END", 
    "_INTRO_CAMERA_START", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getHOGeneralConfig", 
    "hangar_camera_manager", 
    "lockNotificationManager", 
    "lockNotifications", 
    "logging", 
    "nextTick", 
    "showHOHangarNameSelectionWindow", 
    "typing", 
    "unlockNotifications"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HOObjects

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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HO_TUTORIAL_NOTIFICATION_LOCK_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hoTutorial

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation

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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.closeMainViewInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.getCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.getCurrentObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.getNavigationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.onVSEObjectChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.setCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.setObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ADD_COLOR_FIR", 
    "ADD_TOY_BIG_GARLANDS", 
    "ADD_TOY_KITCHEN_ATTRACTION", 
    "ADD_TOY_KITCHEN_BBQ", 
    "ADD_TOY_KITCHEN_TABLE", 
    "ADD_TOY_SNOWTANK", 
    "ADD_TOY_SNOWTANK_LIGHT", 
    "ADD_TOY_TREE", 
    "ADD_TOY_TREE_DOWN", 
    "ALBUM_SELECT_2018", 
    "ALBUM_SELECT_2018_EXIT", 
    "ALBUM_SELECT_2019", 
    "ALBUM_SELECT_2019_EXIT", 
    "ALBUM_SELECT_2020", 
    "ALBUM_SELECT_2020_EXIT", 
    "ALBUM_SELECT_2021", 
    "ALBUM_SELECT_2021_EXIT", 
    "ALBUM_SELECT_2022", 
    "ALBUM_SELECT_2022_EXIT", 
    "ALBUM_SELECT_2023", 
    "ALBUM_SELECT_2023_EXIT", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_A_EXIT", 
    "CELEBRITY_CAT", 
    "CELEBRITY_CAT_EXIT", 
    "CELEBRITY_EXIT", 
    "CELEBRITY_HQ", 
    "CELEBRITY_HQ_EXIT", 
    "CELEBRITY_SCREEN_REWARD", 
    "CELEBRITY_SCREEN_REWARD_EXIT", 
    "CHALLENGE", 
    "CHALLENGE_EXIT", 
    "CHANGE_CITY_NAME", 
    "CITY_NAME_SELECTING_ENTER", 
    "ENTER_CUSTOM", 
    "FAIR", 
    "FAIR_EXIT", 
    "FRIENDS", 
    "FRIENDS_EXIT", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "GIFT_MACHINE_DEFAULT_TRANSITION", 
    "GIFT_MACHINE_SWITCH", 
    "GLADE", 
    "GLADE_EXIT", 
    "MARKETPLACE", 
    "MARKETPLACE_EXIT", 
    "REMOVE_COLOR_FIR", 
    "REMOVE_SACK_OWNER_EFFECT", 
    "REMOVE_TOY_EFFECT_CIRCLE", 
    "REMOVE_TOY_EFFECT_EXPL", 
    "REMOVE_TOY_EFFECT_SMALL", 
    "RESOURCES", 
    "RESOURCES_EXIT", 
    "REWARDS_LEVELS", 
    "REWARDS_LEVELS_EXIT", 
    "SACK_OWNER", 
    "SACK_OWNER_EXIT", 
    "SIDE_BAR_CLICK", 
    "SNOWTANK", 
    "SNOWTANK_EXIT", 
    "TAB_BAR_CLICK", 
    "TOYS", 
    "TOYS_EXIT", 
    "TRANSITION_CELEBRITY", 
    "TRANSITION_FAIR", 
    "TRANSITION_INSTALLATION", 
    "TRANSITION_RESOURCES", 
    "TRANSITION_TREE", 
    "TREE", 
    "TREE_EXIT", 
    "TUTORIAL_START", 
    "UNDER_SPACE", 
    "UNDER_SPACE_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.onEnterView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.onExitView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setEnterViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setFriendHangarState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setGiftMachineAnimState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setGiftMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isShop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setHangarFilteredState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setHangarPlaceFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setOverlayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, group, switch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_HolidayOpsTutorialController__getCameraEvents", 
    "_HolidayOpsTutorialController__getCameraInitializeEvents", 
    "_HolidayOpsTutorialController__getEvents", 
    "_HolidayOpsTutorialController__onCameraSwitched", 
    "_HolidayOpsTutorialController__onEventStateChanged", 
    "_HolidayOpsTutorialController__onInterrupt", 
    "_HolidayOpsTutorialController__onNewCameraAdded", 
    "_HolidayOpsTutorialController__onSpaceCreate", 
    "_HolidayOpsTutorialController__onSpaceDestroy", 
    "_HolidayOpsTutorialController__setHangarNameSetToken", 
    "_HolidayOpsTutorialController__startTutorial", 
    "_HolidayOpsTutorialController__startTutorialIntroFlyby", 
    "_HolidayOpsTutorialController__subscribe", 
    "_HolidayOpsTutorialController__switchByCameraName", 
    "_HolidayOpsTutorialController__unsubscribe", 
    "_HolidayOpsTutorialController__updateState", 
    "_cameraManager", 
    "_guiLoader", 
    "_hangarSpace", 
    "_hoController", 
    "_isHolidayOpsSpace", 
    "_itemsCache", 
    "_overlay", 
    "_settingsCore", 
    "_storyModeCtrl", 
    "canStartTutorial", 
    "inProgress", 
    "markNameSelected", 
    "moveCameraToOverview", 
    "moveCameraToTop", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "resetCameraToObject", 
    "startIntro"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__getCameraEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__getCameraInitializeEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onEventStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onInterrupt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onNewCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onSpaceDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__setHangarNameSetToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__startTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__startTutorialIntroFlyby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (handlers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (handlers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._cameraManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._isHolidayOpsSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.canStartTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.inProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.markNameSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.moveCameraToOverview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** User Interface, Camera and View, Equipment and Consumables

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.moveCameraToTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.resetCameraToObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.startIntro

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Logging and Diagnostics

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController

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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Equipment and Consumables

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "canStartTutorial", 
    "inProgress", 
    "markNameSelected", 
    "moveCameraToOverview", 
    "moveCameraToTop", 
    "onFlybyFinished", 
    "onIntroEnd", 
    "resetCameraToObject", 
    "startIntro"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.canStartTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.inProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.markNameSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.moveCameraToOverview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** User Interface, Camera and View, Equipment and Consumables

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.moveCameraToTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.resetCameraToObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.startIntro

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache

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

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isActive", 
    "onStateChanged", 
    "setOverlayState", 
    "waitShow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController.setOverlayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController.waitShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.NewYearStorageKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BOOL_FLAGS", 
    "NY_INTRO_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller.TypeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CHANGE", 
    "WELCOME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_tutorial_controller.TypeView._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.TypeView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_tutorial_controller._INTRO_CAMERA_END

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Camera_Intro_End

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller._INTRO_CAMERA_START

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Camera_Intro

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_tutorial_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### holiday_ops.gui.game_control.ho_tutorial_controller.getHOGeneralConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_tutorial_controller.lockNotificationManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_tutorial_controller.lockNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_tutorial_controller.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### holiday_ops.gui.game_control.ho_tutorial_controller.showHOHangarNameSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.game_control.ho_tutorial_controller.unlockNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

## Relationships

- holiday_ops.gui.game_control.ho_tutorial_controller - **IMPORTS** -> cgf_components.hangar_camera_manager (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_tutorial_controller.TypeView - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.TypeView - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.TypeView._member_type_ (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.NewYearStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.resetCameraToObject (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.markNameSelected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.moveCameraToOverview (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.canStartTutorial (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.startIntro (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.moveCameraToTop (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.inProgress (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController.waitShow (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController.isActive (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.exitQueue (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.goToQueue (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.stopMusic (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.startBattleMusic (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.quitBattle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.startMusic (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.awardShown (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isMissionLocked (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.filterMissions (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.getNextMission (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isInPrb (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.getFirstMission (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isOnboarding (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.needToShowAward (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.missions (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.selectedMissionId (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.goToHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.settings (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.goToBattle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.switchPrb (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_tutorial_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.EventManager - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.EventManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.EventManager.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.EventManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.EventManager.register (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **INHERITS** -> holiday_ops.skeletons.game_control.IHolidayOpsTutorialController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.markNameSelected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.canStartTutorial (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__switchByCameraName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.startIntro (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__getCameraInitializeEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.onConnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.moveCameraToOverview (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onNewCameraAdded (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._isHolidayOpsSpace (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__getCameraEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__setHangarNameSetToken (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.resetCameraToObject (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__getEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onSpaceDestroy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__unsubscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onInterrupt (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._cameraManager (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__startTutorialIntroFlyby (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__updateState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onSpaceCreate (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__subscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__startTutorial (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onEventStateChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.moveCameraToTop (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.inProgress (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onCameraSwitched (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller - **IMPORTS** -> CGF (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_tutorial_controller.HOObjects - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.onVSEObjectChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.scale (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.formatters (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.tutorial (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_tutorial_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.Event - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_tutorial_controller.Event.clear (Runtime class dictionary)