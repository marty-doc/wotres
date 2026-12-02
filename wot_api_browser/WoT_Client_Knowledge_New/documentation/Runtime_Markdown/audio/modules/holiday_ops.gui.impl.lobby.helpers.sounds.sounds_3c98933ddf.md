# holiday_ops.gui.impl.lobby.helpers.sounds.sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.helpers.sounds.sounds
- **Objects:** 105
- **Updated:** 2026-12-02 11:19:19

## Objects

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CommonSoundSpaceSettings", 
    "HO_MAIN_VIEW_SOUND_SPACE", 
    "HolidayOpsSoundConfigKeys", 
    "HolidayOpsSoundEvents", 
    "HolidayOpsSoundStates", 
    "HolidayOpsSoundVars", 
    "HolidayOpsSoundsManager", 
    "IHolidayOpsController", 
    "States", 
    "StatesGroup", 
    "WWISE", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER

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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonSoundSpaceSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.autoStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.enterEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.entranceStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.exitEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.exitStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.parentSpace

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.persistentSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.priorities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.stoppableSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HO_MAIN_VIEW_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundConfigKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ENTRANCE_EVENT", 
    "EXIT_EVENT", 
    "STATE_GROUP", 
    "STATE_VALUE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_HQ", 
    "CHALLENGE", 
    "FAIR", 
    "FRIENDS", 
    "FRIEND_HANGAR", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "HANGAR", 
    "HANGAR_VENDOR", 
    "HANGAR_VENDOR_ANIM", 
    "HANGAR_VENDOR_ANIM_OFF", 
    "HANGAR_VENDOR_ANIM_ON", 
    "HANGAR_VENDOR_MAIN", 
    "HANGAR_VENDOR_SHOP", 
    "MARKETPLACE", 
    "RESOURCES", 
    "REWARDS_LEVELS", 
    "SACK_OWNER", 
    "SNOWTANK", 
    "STATE_CELEBRITY", 
    "STATE_OVERLAY_HANGAR_GENERAL", 
    "STATE_OVERLAY_HANGAR_GENERAL_OFF", 
    "STATE_OVERLAY_HANGAR_GENERAL_ON", 
    "TOYS", 
    "TREE", 
    "UNDER_SPACE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundVars

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "RTPC_LEVEL_ATMOSPHERE", 
    "STATE_NEWYEAR_PLACE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager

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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.onEnterView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.onExitView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setEnterViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setFriendHangarState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setGiftMachineAnimState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setGiftMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isShop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setHangarFilteredState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setHangarPlaceFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setOverlayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, group, switch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.States

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "HANGAR_FILTERED_OFF", 
    "HANGAR_FILTERED_ON", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VIDEO_OVERLAY_OFF", 
    "VIDEO_OVERLAY_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.helpers.sounds.sounds.StatesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HANGAR_FILTERED", 
    "HANGAR_PLACE", 
    "HANGAR_PLACE_BATTLE_PASS", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_GENERAL", 
    "VIDEO_OVERLAY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER.getIterator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER.hasValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER.ALL (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CONST_CONTAINER.hasKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.StatesGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.States - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundVars - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings._make (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.name (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.helpers.sounds.sounds.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds - **IMPORTS** -> WWISE (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.helpers.sounds.sounds.HolidayOpsSoundConfigKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)