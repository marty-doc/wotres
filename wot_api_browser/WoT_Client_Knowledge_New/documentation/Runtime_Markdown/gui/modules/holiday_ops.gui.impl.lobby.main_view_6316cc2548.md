# holiday_ops.gui.impl.lobby.main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.main_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:19:23

## Objects

### holiday_ops.gui.impl.lobby.main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "AnimationLevelUpStates", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "GladeTownState", 
    "GladeVisibilityEvent", 
    "HOMainMenu", 
    "HOSidebar", 
    "HOWidgetTopMenu", 
    "HO_MAIN_VIEW_SOUND_SPACE", 
    "HolidayOpsNavigation", 
    "HolidayOpsObserver", 
    "HolidayOpsSoundEvents", 
    "HolidayOpsSoundsManager", 
    "IAppLoader", 
    "IFriendServiceController", 
    "IHangarSpace", 
    "IHolidayOpsController", 
    "IRoutableView", 
    "ISettingsCore", 
    "LobbySimpleEvent", 
    "LootboxEntryPointPresenter", 
    "MainView", 
    "MainViewModel", 
    "MainViewWindow", 
    "MainViews", 
    "R", 
    "SelectVehicleForDiscountPopover", 
    "SubModelPresenter", 
    "ViewComponent", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "_PresentersMap", 
    "_STAGE_ENABLED_TAB", 
    "_SubModelInfo", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getLobbyStateMachine", 
    "iteritems", 
    "nextTick", 
    "partial", 
    "showHangar", 
    "typing", 
    "uniprof", 
    "viewvalues", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.AnimationLevelUpStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "IDLE", 
    "MAXLEVEL", 
    "PENDING", 
    "WIDGET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.AnimationLevelUpStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.AnimationLevelUpStates"
}

**Additional Topics:** Animation, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.GladeTownState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.GladeTownState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.GladeTownState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.GladeVisibilityEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "END_FADE_IN", 
    "END_FADE_OUT", 
    "GLADE_FINALIZE", 
    "START_FADE_IN", 
    "START_FADE_OUT"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HOSidebar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_HOSidebar__celebrityController", 
    "_HOSidebar__celebritySceneController", 
    "_HOSidebar__checkCooldown", 
    "_HOSidebar__clearTabs", 
    "_HOSidebar__fillTabs", 
    "_HOSidebar__friendsService", 
    "_HOSidebar__getEntranceSoundEvent", 
    "_HOSidebar__getExitSoundEvent", 
    "_HOSidebar__getSoundEvent", 
    "_HOSidebar__getSoundStateGroup", 
    "_HOSidebar__getSoundStateValue", 
    "_HOSidebar__hoController", 
    "_HOSidebar__onCelebCompletedTokensUpdated", 
    "_HOSidebar__onChangeTab", 
    "_HOSidebar__onDataUpdated", 
    "_HOSidebar__onExitTab", 
    "_HOSidebar__onFriendsUpdated", 
    "_HOSidebar__onInventoryUpdate", 
    "_HOSidebar__onQuestUpdated", 
    "_HOSidebar__onResourcesUpdated", 
    "_HOSidebar__onSacksUpdated", 
    "_HOSidebar__onSettingsChanged", 
    "_HOSidebar__onSwitchView", 
    "_HOSidebar__onTriggerHintsStateChanged", 
    "_HOSidebar__onWalletStatusChanged", 
    "_HOSidebar__selectTab", 
    "_HOSidebar__settingsCore", 
    "_HOSidebar__triggerHintsController", 
    "_HOSidebar__updateTabs", 
    "_HOSidebar__validateTabs", 
    "_HOSidebar__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__checkCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__clearTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__fillTabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__getEntranceSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__getExitSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__getSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__getSoundStateGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__getSoundStateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onCelebCompletedTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onChangeTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keys, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onExitTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onFriendsUpdated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onQuestUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onResourcesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onSacksUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onSwitchView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onTriggerHintsStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onWalletStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__selectTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__updateTabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__validateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HOSidebar._initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOSidebar.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HOSidebar"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HOWidgetTopMenu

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

### holiday_ops.gui.impl.lobby.main_view.HO_MAIN_VIEW_SOUND_SPACE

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

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundEvents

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager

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

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.onEnterView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.onExitView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setEnterViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setFriendHangarState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setGiftMachineAnimState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setGiftMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isShop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setHangarFilteredState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setHangarPlaceFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setOverlayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, group, switch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage, Python API and Object Model

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IRoutableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.IRoutableView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.LobbySimpleEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_RESULTS_POSTED", 
    "BATTLE_RESULTS_PROCESSED", 
    "BATTLE_RESULTS_SHOW_QUEST", 
    "CHANGE_SOUND_ENVIRONMENT", 
    "CLOSE_HELPLAYOUT", 
    "EVENTS_UPDATED", 
    "HIDE_HANGAR", 
    "NOTIFY_CURSOR_DRAGGING", 
    "NOTIFY_CURSOR_OVER_3DSCENE", 
    "NOTIFY_SPACE_MOVED", 
    "PREMIUM_BOUGHT", 
    "PREMIUM_XP_BONUS_CHANGED", 
    "SHOW_HELPLAYOUT", 
    "UPDATE_TANK_PARAMS", 
    "VEHICLE_PREVIEW_HIDDEN", 
    "WAITING_HIDDEN", 
    "WAITING_SHOWN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_LootboxEntryPointPresenter__fillEventInfo", 
    "_LootboxEntryPointPresenter__getEnabled", 
    "_LootboxEntryPointPresenter__getEventExpireTime", 
    "_LootboxEntryPointPresenter__itemsCache", 
    "_LootboxEntryPointPresenter__lobbyContext", 
    "_LootboxEntryPointPresenter__lootBoxes", 
    "_LootboxEntryPointPresenter__onAvailabilityChanged", 
    "_LootboxEntryPointPresenter__onBoxesCountChanged", 
    "_LootboxEntryPointPresenter__onLootBoxesStatusChanged", 
    "_LootboxEntryPointPresenter__onServerSettingsChanged", 
    "_LootboxEntryPointPresenter__showMain", 
    "_LootboxEntryPointPresenter__updateBoxesCount", 
    "_LootboxEntryPointPresenter__updateTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MainView__appLoader", 
    "_MainView__exitSubView", 
    "_MainView__friendsService", 
    "_MainView__handleStartFadeIn", 
    "_MainView__handleStartFadeOut", 
    "_MainView__hangarSpace", 
    "_MainView__hideWaiting", 
    "_MainView__hoController", 
    "_MainView__onChangeFriendService", 
    "_MainView__onClose", 
    "_MainView__onCloseClick", 
    "_MainView__onGlobalFadeIn", 
    "_MainView__onGlobalFadeOut", 
    "_MainView__onStartClose", 
    "_MainView__onStateChanged", 
    "_MainView__registerSubModels", 
    "_MainView__settingsCore", 
    "_MainView__showWaiting", 
    "_MainView__switchSubView", 
    "_MainView__updateWaitingStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_initChildren", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "currentPresenter", 
    "getRouterModel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__exitSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exitMenuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__handleStartFadeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__handleStartFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onChangeFriendService

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onCloseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onGlobalFadeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onGlobalFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onStartClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__registerSubModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__showWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__switchSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._MainView__updateWaitingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isWaitingShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.MainView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.main_view.MainView._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView.currentPresenter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_initialize", 
    "backButton", 
    "challengeModel", 
    "friendChallengeModel", 
    "friendGladeModel", 
    "friendsModel", 
    "getBackButtonType", 
    "getChallengeModelType", 
    "getFriendChallengeModelType", 
    "getFriendGladeModelType", 
    "getFriendsModelType", 
    "getGiftMachineModelType", 
    "getGladeModelType", 
    "getIsGlobalFaded", 
    "getIsWaitingShown", 
    "getMainMenuType", 
    "getMarketplaceModelType", 
    "getRewardsModelType", 
    "getRouterType", 
    "getSidebarType", 
    "getSwitchState", 
    "getViewType", 
    "giftMachineModel", 
    "gladeModel", 
    "mainMenu", 
    "marketplaceModel", 
    "onClose", 
    "onFadeInDone", 
    "onGlobalFadeIn", 
    "onGlobalFadeOut", 
    "onStartClose", 
    "rewardsModel", 
    "router", 
    "setIsGlobalFaded", 
    "setIsWaitingShown", 
    "setSwitchState", 
    "setViewType", 
    "sidebar"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.backButton

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.challengeModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.friendChallengeModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.friendGladeModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.friendsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getBackButtonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getChallengeModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getFriendChallengeModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getFriendGladeModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getFriendsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getGiftMachineModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getGladeModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getIsGlobalFaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getIsWaitingShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getMainMenuType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getMarketplaceModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getRewardsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getSidebarType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getSwitchState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.giftMachineModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.gladeModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.mainMenu

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.marketplaceModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.rewardsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.setIsGlobalFaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.setIsWaitingShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.setSwitchState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.setViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewModel.sidebar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.MainViewWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### holiday_ops.gui.impl.lobby.main_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SelectVehicleForDiscountPopover__itemsCache", 
    "_SelectVehicleForDiscountPopover__onResync", 
    "_SelectVehicleForDiscountPopover__onSelectVehicle", 
    "_SelectVehicleForDiscountPopover__onSetVariadicID", 
    "_SelectVehicleForDiscountPopover__setItem", 
    "_SelectVehicleForDiscountPopover__updateData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onSetVariadicID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewComponent"
}

### holiday_ops.gui.impl.lobby.main_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.main_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.main_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### holiday_ops.gui.impl.lobby.main_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.WindowImpl"
}

### holiday_ops.gui.impl.lobby.main_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.WindowImpl"
}

### holiday_ops.gui.impl.lobby.main_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.WindowImpl"
}

### holiday_ops.gui.impl.lobby.main_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.WindowImpl"
}

### holiday_ops.gui.impl.lobby.main_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.WindowImpl"
}

### holiday_ops.gui.impl.lobby.main_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.WindowImpl"
}

### holiday_ops.gui.impl.lobby.main_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.WindowImpl"
}

### holiday_ops.gui.impl.lobby.main_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.WindowImpl"
}

### holiday_ops.gui.impl.lobby.main_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view.WindowImpl"
}

### holiday_ops.gui.impl.lobby.main_view._PresentersMap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_PresentersMap__loadChallenge", 
    "_PresentersMap__loadFriendChallenge", 
    "_PresentersMap__loadFriendGlade", 
    "_PresentersMap__loadFriends", 
    "_PresentersMap__loadGiftMachine", 
    "_PresentersMap__loadGlade", 
    "_PresentersMap__loadMarketplace", 
    "_PresentersMap__loadRewards", 
    "_PresentersMap__makeLoadersMap", 
    "_PresentersMap__makeSubModel", 
    "_PresentersMap__tryToLoadPresenter", 
    "clear", 
    "presenterValues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadFriendChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadFriendGlade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadGiftMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadGlade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadMarketplace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__makeLoadersMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__makeSubModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__tryToLoadPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._PresentersMap.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._PresentersMap.presenterValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._PresentersMap"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._SubModelInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_SubModelInfo(ID, presenter, canBeLoaded)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ID", 
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "canBeLoaded", 
    "presenter"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._SubModelInfo.ID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._SubModelInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._SubModelInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _SubModelInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._SubModelInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _SubModelInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._SubModelInfo.canBeLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view._SubModelInfo.presenter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### holiday_ops.gui.impl.lobby.main_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.main_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.main_view.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.MainView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.MainView - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__handleStartFadeOut (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._getListeners (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainView.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__hideWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView.getRouterModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainView.currentPresenter (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__registerSubModels (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._onLoaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onClose (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onStartClose (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onGlobalFadeIn (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__updateWaitingStatus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__showWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__exitSubView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onCloseClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onGlobalFadeOut (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__handleStartFadeIn (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__switchSubView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainView._MainView__onChangeFriendService (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.IRoutableView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IRoutableView.getRouterModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__setItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onSelectVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__updateData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onSetVariadicID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onResync (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SelectVehicleForDiscountPopover._toModelItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._SubModelInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view._SubModelInfo - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._SubModelInfo._replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._SubModelInfo - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._SubModelInfo._make (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._SubModelInfo - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view._SubModelInfo.ID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view._SubModelInfo - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view._SubModelInfo.presenter (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view._SubModelInfo - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._SubModelInfo._asdict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._SubModelInfo - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view._SubModelInfo.canBeLoaded (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.WindowImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.WindowImpl._onClosed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.WindowImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.WindowImpl._onMinimize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.WindowImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.WindowImpl.center (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.WindowImpl - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.WindowImpl.area (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.WindowImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.WindowImpl.move (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.WindowImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.WindowImpl.cascade (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.WindowImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.WindowImpl - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.WindowImpl.windowModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.WindowImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.GladeTownState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.GladeTownState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.GladeTownState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.LobbySimpleEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__checkCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onSwitchView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__clearTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onExitTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onQuestUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__getSoundStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__selectTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__updateTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onSacksUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onFriendsUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__fillTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onResourcesUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__getExitSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onWalletStatusChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onTriggerHintsStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onChangeTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onCelebCompletedTokensUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__getSoundStateValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__validateTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__onInventoryUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__getSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOSidebar._HOSidebar__getEntranceSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOWidgetTopMenu - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.main_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.ViewSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.main_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.AnimationLevelUpStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.AnimationLevelUpStates - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.AnimationLevelUpStates._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getFriendGladeModelType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getChallengeModelType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.giftMachineModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getRouterType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getIsGlobalFaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getSidebarType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.gladeModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.marketplaceModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.challengeModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.sidebar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getIsWaitingShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getBackButtonType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.friendChallengeModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getRewardsModelType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.friendsModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.friendGladeModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getFriendsModelType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getGladeModelType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.setIsWaitingShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getGiftMachineModelType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.setSwitchState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getMainMenuType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.setViewType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getMarketplaceModelType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.setIsGlobalFaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getSwitchState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.mainMenu (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.rewardsModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getViewType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.getFriendChallengeModelType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.router (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.MainViewModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.MainViewModel.backButton (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.GladeVisibilityEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap.presenterValues (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadMarketplace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadFriendGlade (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__makeSubModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadFriendChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadGlade (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__tryToLoadPresenter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__loadGiftMachine (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view._PresentersMap - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view._PresentersMap._PresentersMap__makeLoadersMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.parentView (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.SubModelPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.main_view - **IMPORTS** -> weakref (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.main_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation.onVSEObjectChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.changeSpace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.createBattle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.attachCursor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.getAppStateID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.createLobby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.detachCursor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.showLobby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.getSpaceID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.syncCursor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.destroyLobby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.getApp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.handleKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.IAppLoader.destroyBattle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.MainViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.MainViews - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.MainViews._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._getListeners (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__onTokensChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__startLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._getCallbacks (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__updateChangedView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__onAccountDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__setAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__updateRerollToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__onSyncCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__needHangarSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__getSoundStateValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__getTabIdx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__onMenuItemSelected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__onEditName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__recreateMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__getExitSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__onHOCoinsUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__onTriggerHintsStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__updateMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__getEntranceSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._onLoaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__onLevelChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__serverSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__tryToDestroyTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__onGoToFriendsView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.main_view.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.main_view.HOMainMenu._HOMainMenu__onSwitchView (Runtime class dictionary)