# advent_calendar.gui.impl.lobby.feature.calendar_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/advent_calendar.gui.impl.lobby.feature.calendar_view
- **Objects:** 304
- **Updated:** 2026-12-02 10:57:20

## Objects

### advent_calendar.gui.impl.lobby.feature.calendar_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ADVENT_CALENDAR_MAIN_WINDOW_SOUND", 
    "ADVENT_CALENDAR_TOKEN", 
    "AdventCalendar", 
    "AdventCalendarAllRewardsTooltip", 
    "AdventCalendarEvent", 
    "AdventCalendarSimpleTooltip", 
    "AsyncEvent", 
    "AsyncScope", 
    "BigWorld", 
    "BrokenPromiseError", 
    "CONFIG_TO_MODEL_MARK_MAP", 
    "CalendarView", 
    "CalendarWindow", 
    "DoorMarkType", 
    "DoorState", 
    "DoorViewModel", 
    "EVENT_BUS_SCOPE", 
    "EventType", 
    "FADE_IN_ANIMATION_TIME", 
    "IAdventCalendarController", 
    "IEventsCache", 
    "IWalletController", 
    "LobbyWindow", 
    "MainViewModel", 
    "Mark", 
    "ProgressionState", 
    "QUEST_COMPLETED_TIMEOUT", 
    "R", 
    "StandardCurrencyProvider", 
    "StatePhase", 
    "TimeoutError", 
    "TooltipConstants", 
    "TooltipData", 
    "URLMacros", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowLayer", 
    "_INVALID_IDX", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "args2params", 
    "backport", 
    "createAdventCalendarSimpleTooltip", 
    "createBackportTooltipDecorator", 
    "decimal_round", 
    "delay", 
    "dependency", 
    "first", 
    "getAccountTokensAmount", 
    "getAdventCalendarSetting", 
    "getDoorState", 
    "getFirstClosedDayID", 
    "getProgressionBonusPacker", 
    "getQuestNeededTokensCount", 
    "isAdventAnimationEnabled", 
    "json", 
    "logging", 
    "nextTick", 
    "pushOpenDoorFailedError", 
    "setAdventCalendarSetting", 
    "showAdventCalendarIntroWindow", 
    "showPurchaseDialogWindow", 
    "showRewardWindow", 
    "time", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.ADVENT_CALENDAR_MAIN_WINDOW_SOUND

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

### advent_calendar.gui.impl.lobby.feature.calendar_view.ADVENT_CALENDAR_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FIRST_ENTRY_NOTIFICATION_SHOWING_DAY", 
    "INTRO_SHOWN", 
    "LAST_DAY_POPUP_SEEN", 
    "LAST_HIGHLIGHTED_DOOR", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AdventCalendarAllRewardsTooltip__adventCalendarController", 
    "_AdventCalendarAllRewardsTooltip__processRewardGroups", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip._AdventCalendarAllRewardsTooltip__processRewardGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rewardGroups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CHANGE_BLUR_STATUS", 
    "INTRO_CLOSE_STARTED", 
    "PROGRESSION_REWARD_VIEWED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarSimpleTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarSimpleTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, payload)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarSimpleTooltip"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.is_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope.registerObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_CalendarView__OPEN_DOOR_ANIM_TIME", 
    "_CalendarView__UPDATE_DOOR_ANIMATION_DELTA_TIME", 
    "_CalendarView__adventController", 
    "_CalendarView__blockAdventWindowUpdates", 
    "_CalendarView__changeBlurState", 
    "_CalendarView__createDoorModel", 
    "_CalendarView__createProgressionInfo", 
    "_CalendarView__createProgressionRewardModels", 
    "_CalendarView__eventsCache", 
    "_CalendarView__fillDoors", 
    "_CalendarView__getPhaseState", 
    "_CalendarView__getProgressionRewardInProgressIdx", 
    "_CalendarView__onBalanceUpdated", 
    "_CalendarView__onDoorOpened", 
    "_CalendarView__onDoorsStateChanged", 
    "_CalendarView__onInfoClick", 
    "_CalendarView__onIntroCloseStarted", 
    "_CalendarView__onOpenDoorAnimEnded", 
    "_CalendarView__onOpenDoorAnimStarted", 
    "_CalendarView__onOpenDownloadLink", 
    "_CalendarView__onProgressionAnimationCompleted", 
    "_CalendarView__onSettingsChange", 
    "_CalendarView__onShowPurchaseDialogWindow", 
    "_CalendarView__onWalletChanged", 
    "_CalendarView__openAdventDoor", 
    "_CalendarView__openIntro", 
    "_CalendarView__releaseAdventWindowUpdates", 
    "_CalendarView__showProgressionRewardWindow", 
    "_CalendarView__showPurchaseDialogWindow", 
    "_CalendarView__showRewardScreen", 
    "_CalendarView__updateModel", 
    "_CalendarView__updateProgressionRewards", 
    "_CalendarView__worldDrawCallback", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_getPostActivePhaseSubTitle", 
    "_getProgressionBonusPacker", 
    "_initialize", 
    "_onClose", 
    "_onLoading", 
    "_wallet", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__blockAdventWindowUpdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__changeBlurState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__createDoorModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, firstClosedDayID, isHighlightDoorAnimationAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__createProgressionInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__createProgressionRewardModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, prevState, prevRequiredTokensAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__fillDoors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__getPhaseState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__getProgressionRewardInProgressIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressionRewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onDoorsStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onInfoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onIntroCloseStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onOpenDoorAnimEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onOpenDoorAnimStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onOpenDownloadLink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onProgressionAnimationCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onShowPurchaseDialogWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__openAdventDoor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__openIntro

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__releaseAdventWindowUpdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__showProgressionRewardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__showPurchaseDialogWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__showRewardScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__updateProgressionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__worldDrawCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Graphics and Rendering

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getPostActivePhaseSubTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getProgressionBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorMarkType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "NONE", 
    "NY_MODE", 
    "NY_START", 
    "RANGE", 
    "WDR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CLOSED", 
    "EXPIRED", 
    "OPENED", 
    "READY_TO_OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorState"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getDayId", 
    "getDoorState", 
    "getIsEnoughResources", 
    "getMark", 
    "getOpenAnimationRequired", 
    "getOpenTimeStamp", 
    "getPrice", 
    "setDayId", 
    "setDoorState", 
    "setIsEnoughResources", 
    "setMark", 
    "setOpenAnimationRequired", 
    "setOpenTimeStamp", 
    "setPrice"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getDoorState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getIsEnoughResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getMark

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getOpenAnimationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getOpenTimeStamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setDoorState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setIsEnoughResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setMark

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setOpenAnimationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setOpenTimeStamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.EventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "OPEN_DOOR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.EventType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.EventType"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.FADE_IN_ANIMATION_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Animation, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController"
}

**Additional Topics:** Entities and Components

### advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow.getInstances

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_initialize", 
    "event", 
    "getBalanceCurrencyValue", 
    "getBalancePluginPath", 
    "getCurrencyIcon", 
    "getCurrencyName", 
    "getCurrencyTooltipId", 
    "getDoorOpenBlocked", 
    "getDoors", 
    "getDoorsType", 
    "getEventType", 
    "getIsAnimationEnabled", 
    "getIsBalancePanelVisible", 
    "getIsCalendarCompleted", 
    "getIsIntroScreenVisible", 
    "getIsWalletAvailable", 
    "getPostEventEndDate", 
    "getPostEventStartDate", 
    "getProgressionRewardsType", 
    "getShowBlur", 
    "getStartTime", 
    "getStatePhase", 
    "getSubTitle", 
    "onAnimationCompleted", 
    "onClose", 
    "onInfoClick", 
    "onOpenDoorAnimEnded", 
    "onOpenDoorAnimStarted", 
    "onOpenDownloadLink", 
    "onShowPurchaseDialog", 
    "progressionRewards", 
    "setBalanceCurrencyValue", 
    "setBalancePluginPath", 
    "setCurrencyIcon", 
    "setCurrencyName", 
    "setCurrencyTooltipId", 
    "setDoorOpenBlocked", 
    "setDoors", 
    "setIsAnimationEnabled", 
    "setIsBalancePanelVisible", 
    "setIsCalendarCompleted", 
    "setIsIntroScreenVisible", 
    "setIsWalletAvailable", 
    "setPostEventEndDate", 
    "setPostEventStartDate", 
    "setShowBlur", 
    "setStartTime", 
    "setStatePhase", 
    "setSubTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.event

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getBalanceCurrencyValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getBalancePluginPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getCurrencyIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getCurrencyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getCurrencyTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getDoorOpenBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getDoors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getDoorsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsAnimationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsBalancePanelVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsCalendarCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsIntroScreenVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getPostEventEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getPostEventStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getProgressionRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getShowBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getStatePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getSubTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.progressionRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setBalanceCurrencyValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setBalancePluginPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setCurrencyIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setCurrencyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setCurrencyTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setDoorOpenBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setDoors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsAnimationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsBalancePanelVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsCalendarCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsIntroScreenVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setPostEventEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setPostEventStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setShowBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setStatePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setSubTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.Mark

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "NONE", 
    "NY", 
    "NY_EVENT", 
    "WDR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.Mark._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.Mark"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.ProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "REWARD_IN_PROGRESS", 
    "REWARD_LOCKED", 
    "REWARD_RECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.ProgressionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ProgressionState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.QUEST_COMPLETED_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Timers and Scheduling

### advent_calendar.gui.impl.lobby.feature.calendar_view.R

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

### advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_StandardCurrencyProvider__DYNAMIC_CURRENCIES_KEY", 
    "_StandardCurrencyProvider__onBalanceChanged", 
    "_itemsCache", 
    "fini", 
    "getBalance", 
    "init"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider._StandardCurrencyProvider__onBalanceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.StatePhase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTIVE_PHASE", 
    "POST_ACTIVE_PHASE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.StatePhase._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.StatePhase"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.TimeoutError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "LOOTBOX", 
    "NOT_ENOUGH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipConstants._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipConstants"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent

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

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.WindowFlags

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

### advent_calendar.gui.impl.lobby.feature.calendar_view.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view._INVALID_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### advent_calendar.gui.impl.lobby.feature.calendar_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### advent_calendar.gui.impl.lobby.feature.calendar_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.createAdventCalendarSimpleTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header, body)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### advent_calendar.gui.impl.lobby.feature.calendar_view.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.delay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### advent_calendar.gui.impl.lobby.feature.calendar_view.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.getAccountTokensAmount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.getAdventCalendarSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.getDoorState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.getFirstClosedDayID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.getProgressionBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.calendar_view.getQuestNeededTokensCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.calendar_view.isAdventAnimationEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### advent_calendar.gui.impl.lobby.feature.calendar_view.pushOpenDoorFailedError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.calendar_view.setAdventCalendarSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.showAdventCalendarIntroWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.showPurchaseDialogWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.showRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.calendar_view.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.set (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent._cancel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.is_set (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.destroy (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.wait (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.Mark - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.Mark - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.Mark._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorMarkType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.setEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._initChildren (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._prepareChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.dependencies (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._setChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._registerChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._constructChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.prepare (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._prepareChildren (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._removeChildren (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._getChildComponents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._unregisterChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._getRoot (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.dependents (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._getChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.isEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip._AdventCalendarAllRewardsTooltip__processRewardGroups (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.dailyQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getGroups (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.prefetcher (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAllQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.questsProgress (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getCompensation (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.isStarted (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.start (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.waitForSync (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.stop (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getActionEntities (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAllEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestByID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getRentAction (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getActions (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.update (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getItemAction (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.EventType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.EventType - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.EventType._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ProgressionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ProgressionState - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.ProgressionState._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view - **IMPORTS** -> json (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.currency_provider.CurrencyProvider (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider._StandardCurrencyProvider__onBalanceChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider.getBalance (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.status (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.componentsStatuses (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.isAvailable (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.isNotAvailable (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.isSyncing (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipConstants - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipConstants - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipConstants._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros.parse (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros._getUserMacrosName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros.hasMarcos (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TimeoutError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view - **IMPORTS** -> typing (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getOpenTimeStamp (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setOpenTimeStamp (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setMark (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getDoorState (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getMark (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setOpenAnimationRequired (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getIsEnoughResources (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getOpenAnimationRequired (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setIsEnoughResources (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setDoorState (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarSimpleTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarSimpleTooltip - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarSimpleTooltip._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsBalancePanelVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setPostEventStartDate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setCurrencyIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getCurrencyName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setPostEventEndDate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsCalendarCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getCurrencyIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsCalendarCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setCurrencyTooltipId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setDoors (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.event (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getPostEventStartDate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getStatePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getSubTitle (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsWalletAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getBalancePluginPath (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getBalanceCurrencyValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsWalletAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getShowBlur (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsIntroScreenVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getPostEventEndDate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getStartTime (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getDoorOpenBlocked (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.progressionRewards (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setDoorOpenBlocked (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setSubTitle (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setBalanceCurrencyValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsBalancePanelVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setBalancePluginPath (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getProgressionRewardsType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsIntroScreenVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getCurrencyTooltipId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getEventType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setShowBlur (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getDoorsType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setStartTime (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setStatePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getDoors (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setCurrencyName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getListeners (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__showProgressionRewardWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.getTooltipData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._onClose (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onDoorsStateChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getPostActivePhaseSubTitle (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onOpenDownloadLink (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__createProgressionInfo (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__showRewardScreen (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onInfoClick (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onShowPurchaseDialogWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__createProgressionRewardModels (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onOpenDoorAnimStarted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.createToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getProgressionBonusPacker (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.createToolTipContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__fillDoors (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onWalletChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__openAdventDoor (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__updateProgressionRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__createDoorModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onIntroCloseStarted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onSettingsChange (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onBalanceUpdated (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__updateModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__worldDrawCallback (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__openIntro (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__releaseAdventWindowUpdates (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__showPurchaseDialogWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__getPhaseState (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__getProgressionRewardInProgressIdx (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__changeBlurState (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onProgressionAnimationCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onOpenDoorAnimEnded (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__blockAdventWindowUpdates (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow._getParent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow.getInstances (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view - **IMPORTS** -> logging (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope.destroy (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope.registerObject (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- advent_calendar.gui.impl.lobby.feature.calendar_view.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StatePhase - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StatePhase - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.StatePhase._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view - **IMPORTS** -> time (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.specialArgs (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.isSpecial (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.isWulfTooltip (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.specialAlias (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.tooltip (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorState - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.calendar_view.DoorState._member_type_ (Runtime class dictionary)