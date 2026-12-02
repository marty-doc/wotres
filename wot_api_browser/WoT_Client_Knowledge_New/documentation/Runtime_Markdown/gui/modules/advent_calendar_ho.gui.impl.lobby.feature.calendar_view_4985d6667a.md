# advent_calendar_ho.gui.impl.lobby.feature.calendar_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/advent_calendar_ho.gui.impl.lobby.feature.calendar_view
- **Objects:** 91
- **Updated:** 2026-12-02 10:57:23

## Objects

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/calendar_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AdventCalendarBigLootBoxTooltip", 
    "BaseCalendarView", 
    "CalendarView", 
    "CalendarWindow", 
    "HOCurrencyProvider", 
    "LobbyWindow", 
    "R", 
    "ResourceBalancePanel", 
    "TooltipConstants", 
    "WindowFlags", 
    "WindowLayer", 
    "absolute_import", 
    "backport", 
    "createAdventCalendarSimpleTooltip", 
    "getProgressionBonusPacker", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_AdventCalendarBigLootBoxTooltip__adventController", 
    "_AdventCalendarBigLootBoxTooltip__fillBonusModelItems", 
    "_AdventCalendarBigLootBoxTooltip__fillViewModel", 
    "_AdventCalendarBigLootBoxTooltip__getModelInfo", 
    "_AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillBonusModelItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (groupModel, groupName, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, lootBoxInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__getModelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__blockAdventWindowUpdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__changeBlurState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__createDoorModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, firstClosedDayID, isHighlightDoorAnimationAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__createProgressionInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__createProgressionRewardModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, prevState, prevRequiredTokensAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__fillDoors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__getPhaseState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__getProgressionRewardInProgressIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressionRewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onDoorsStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onInfoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onIntroCloseStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onOpenDoorAnimEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onOpenDoorAnimStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onOpenDownloadLink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onProgressionAnimationCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onShowPurchaseDialogWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__openAdventDoor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__openIntro

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__releaseAdventWindowUpdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__showProgressionRewardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__showPurchaseDialogWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__showRewardScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__updateProgressionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__worldDrawCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Graphics and Rendering

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getPostActivePhaseSubTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getProgressionBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BALANCE_PANEL_RESOURCE", 
    "_CalendarView__isConvertPopoverAvailable", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents", 
    "_getPostActivePhaseSubTitle", 
    "_getProgressionBonusPacker", 
    "_onLoading", 
    "createToolTipContent"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__isConvertPopoverAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._getPostActivePhaseSubTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._getProgressionBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarWindow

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_HOCurrencyProvider__onBalanceUpdated", 
    "_hoController", 
    "fini", 
    "getBalance", 
    "icon", 
    "init", 
    "name"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider._HOCurrencyProvider__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow.getInstances

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.R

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ResourceBalancePanel__getCollectState", 
    "_ResourceBalancePanel__hoController", 
    "_ResourceBalancePanel__onBalanceUpdated", 
    "_ResourceBalancePanel__onCollectResources", 
    "_ResourceBalancePanel__onGoToResources", 
    "_ResourceBalancePanel__onWalletChanged", 
    "_ResourceBalancePanel__updateCollecting", 
    "_ResourceBalancePanel__updateResources", 
    "_ResourceBalancePanel__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createPopOverContent", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__getCollectState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onCollectResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onGoToResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__updateCollecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__updateResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.TooltipConstants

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.TooltipConstants._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.TooltipConstants"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.WindowFlags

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.WindowLayer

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.createAdventCalendarSimpleTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header, body)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.getProgressionBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._getChildComponents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._getProgressionBonusPacker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__isConvertPopoverAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._getPostActivePhaseSubTitle (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.currency_provider.CurrencyProvider (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.name (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.icon (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.getBalance (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.fini (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.init (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider._HOCurrencyProvider__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onWalletChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onGoToResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__getCollectState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onCollectResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__updateResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel.createPopOverContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__updateCollecting (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow._getParent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow.getInstances (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view - **IMPORTS** -> typing (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__getModelInfo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillBonusModelItems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillViewModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.TooltipConstants - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.TooltipConstants - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.TooltipConstants._member_type_ (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getListeners (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__showProgressionRewardWindow (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.getTooltipData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._onClose (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onDoorsStateChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getPostActivePhaseSubTitle (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onOpenDownloadLink (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__createProgressionInfo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__showRewardScreen (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onInfoClick (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onShowPurchaseDialogWindow (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__createProgressionRewardModels (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onOpenDoorAnimStarted (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onDoorOpened (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.createToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getProgressionBonusPacker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__fillDoors (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onWalletChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__openAdventDoor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__updateProgressionRewards (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__createDoorModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onIntroCloseStarted (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onSettingsChange (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__updateModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__worldDrawCallback (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__openIntro (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__releaseAdventWindowUpdates (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__showPurchaseDialogWindow (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__getPhaseState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__getProgressionRewardInProgressIdx (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__changeBlurState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onProgressionAnimationCompleted (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onOpenDoorAnimEnded (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__blockAdventWindowUpdates (Runtime class dictionary)