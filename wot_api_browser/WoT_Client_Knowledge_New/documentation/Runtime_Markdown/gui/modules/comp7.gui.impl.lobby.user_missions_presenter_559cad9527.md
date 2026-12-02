# comp7.gui.impl.lobby.user_missions_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.user_missions_presenter
- **Objects:** 135
- **Updated:** 2026-12-02 10:58:24

## Objects

### comp7.gui.impl.lobby.user_missions_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/user_missions_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BattlePassPresenter", 
    "COMP7_HANGAR_ALIASES", 
    "Comp7OverlapCtrlMixin", 
    "Comp7UserMissionsPresenter", 
    "EntryPointPresenter", 
    "EventBannersPresenter", 
    "QuestsPresenter", 
    "R", 
    "UserMissionsPresenter", 
    "WeeklyQuestsWidgetPresenter", 
    "_BattlePassPresenter", 
    "_EventBannersPresenter", 
    "_QuestsPresenter", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "GROUP", 
    "_BattlePassPresenter__battlePass", 
    "_BattlePassPresenter__hangarSpace", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createInProgressTooltipView", 
    "_delayedUpdateAfterSpaceCreated", 
    "_fillLastSeen", 
    "_fillModel", 
    "_fillViewModel", 
    "_finalize", 
    "_getAppearAnimationState", 
    "_getEvents", 
    "_getTimeLeft", 
    "_getUncompletedExtraChapterID", 
    "_getWidgetState", 
    "_hasExtraChapter", 
    "_isIntroAnimationPlayed", 
    "_needToRemindExtraChapter", 
    "_needToShowExtraIntro", 
    "_onBattlePassChanged", 
    "_onClick", 
    "_onIntroAnimationPlayed", 
    "_onLoading", 
    "_onOffersUpdated", 
    "_onPointsUpdated", 
    "_onSpaceCreate", 
    "_onWidgetUnmounted", 
    "_preInitModel", 
    "_rawUpdate", 
    "_savePresenterLastState", 
    "_updateData", 
    "_updateOptional", 
    "_updateViewModel", 
    "battlePassService", 
    "createToolTipContent", 
    "hasDeferModelUpdate", 
    "isVisible", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Timers and Scheduling

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillLastSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, chapterID, points, level, rewards, rewardsHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, chapterID, points, limit, level, rewardsHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getAppearAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, widgetState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getWidgetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBattlePassExtraChapterSeen, isBattlePassHolidayChapterSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._hasExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBattlePassExtraChapterSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onBattlePassChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Store and Purchases

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._preInitModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._savePresenterLastState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateOptional

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.COMP7_HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS", 
    "COMP7_CONFIGURABLE_VEHICLE_PREVIEW", 
    "COMP7_LOBBY_HANGAR", 
    "COMP7_OLS_ENTRY_POINT", 
    "COMP7_PRIME_TIME_ALIAS", 
    "COMP7_STYLE_PREVIEW", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_WCI_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.Comp7OverlapCtrlMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.Comp7OverlapCtrlMixin._onVisibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.Comp7OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.Comp7UserMissionsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CHILDREN", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.Comp7UserMissionsPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.Comp7UserMissionsPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_EntryPointPresenter__comp7Controller", 
    "_EntryPointPresenter__onAnimationEnd", 
    "_EntryPointPresenter__onEntryPointAnimationSeen", 
    "_EntryPointPresenter__onOpenMetaClick", 
    "_EntryPointPresenter__updateProgressionData", 
    "_EntryPointPresenter__updateQualificationData", 
    "_EntryPointPresenter__updateRating", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_rawUpdate", 
    "_updateViewModel", 
    "createToolTipContent", 
    "getPrevUmgProgressionPointsSeen", 
    "setUmgProgressionPointsSeen", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Animation, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Animation, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onOpenMetaClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__updateProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__updateQualificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__updateRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.getPrevUmgProgressionPointsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.setUmgProgressionPointsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (curPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "GROUP", 
    "_EventBannersPresenter__hangarSpace", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_allBannersOnDisappear", 
    "_delayedUpdateAfterSpaceCreated", 
    "_eventsService", 
    "_fillBannerModel", 
    "_finalize", 
    "_getEventEntries", 
    "_getEvents", 
    "_onAppearAnimationPlayed", 
    "_onBannerUpdate", 
    "_onEventClicked", 
    "_onEventsUpdated", 
    "_onLoading", 
    "_onSpaceCreate", 
    "_pickPendingAnimationIfExist", 
    "_rawUpdate", 
    "_updateBanner", 
    "createToolTipContent", 
    "isVisible", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._allBannersOnDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._delayedUpdateAfterSpaceCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Timers and Scheduling

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._fillBannerModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._getEventEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onAppearAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onBannerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onEventClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onEventsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._pickPendingAnimationIfExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bannerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._updateBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "GROUP", 
    "_QuestsPresenter__onMarkAsViewed", 
    "_QuestsPresenter__onMissionClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getModel", 
    "_getQuestFromEvent", 
    "_onChanged", 
    "_onLoading", 
    "_onMissionsChanged", 
    "_packBonuses", 
    "_rawUpdate", 
    "_subscribe", 
    "_unsubscribe", 
    "_updateCurrentMissionCountDown", 
    "_updateViewModel", 
    "createToolTipContent", 
    "eventsCache", 
    "isVisible", 
    "missionsService", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getQuestFromEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onMissionsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data, bonusPacker, sortKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, BigWorld Engine, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_CHILDREN", 
    "_DEFAULT_SLIDE_ID", 
    "_UserMissionsPresenter__onConfigModelUpdated", 
    "_UserMissionsPresenter__removeGroup", 
    "_WIDGET_ALIAS", 
    "_WIDGET_SLIDER_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addChild", 
    "_addChildren", 
    "_addPlugin", 
    "_getChildComponents", 
    "_getEvents", 
    "_missionsContainerService", 
    "_onGroupVisibilityChanged", 
    "_onHidePlugin", 
    "_onLoading", 
    "_onShowPlugin", 
    "_onSlideChanged", 
    "_removeChild", 
    "_updatePlugins", 
    "_updateSelectedSlide", 
    "_updateSlides", 
    "_widgetService", 
    "slides", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groups, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._WIDGET_ALIAS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onHidePlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onShowPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onSlideChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSlide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updatePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSlides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.slides

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_WeeklyQuestsWidgetPresenter__comp7WeeklyQuestsCtrl", 
    "_WeeklyQuestsWidgetPresenter__eventsCache", 
    "_WeeklyQuestsWidgetPresenter__getQuestsState", 
    "_WeeklyQuestsWidgetPresenter__onGoToRewardsSelection", 
    "_WeeklyQuestsWidgetPresenter__onGoToWeeklyQuests", 
    "_WeeklyQuestsWidgetPresenter__onMarkAsViewed", 
    "_WeeklyQuestsWidgetPresenter__onPollServerTime", 
    "_WeeklyQuestsWidgetPresenter__onWeeklyQuestsUpdated", 
    "_WeeklyQuestsWidgetPresenter__setPrevQuestData", 
    "_WeeklyQuestsWidgetPresenter__updateQuestData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_rawUpdate", 
    "_updateViewModel", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__getQuestsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToRewardsSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onPollServerTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onWeeklyQuestsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__setPrevQuestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__updateQuestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, questNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter._BattlePassPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EventBannersPresenter__ALLOWED_EVENT_IDS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEventEntries"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter._getEventEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.user_missions_presenter._QuestsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.user_missions_presenter.Comp7UserMissionsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.Comp7UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.Comp7UserMissionsPresenter._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.COMP7_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getQuestFromEvent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._unsubscribe (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onMissionsChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._subscribe (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.Comp7OverlapCtrlMixin - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.Comp7OverlapCtrlMixin - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.Comp7OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter._QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter._QuestsPresenter - **INHERITS** -> comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **INHERITS** -> comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onMarkAsViewed (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__setPrevQuestData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__updateQuestData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onPollServerTime (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onWeeklyQuestsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__getQuestsState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter - **INHERITS** -> comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter._getEventEntries (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **INHERITS** -> comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__updateProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.getPrevUmgProgressionPointsSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.setUmgProgressionPointsSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onOpenMetaClick (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__updateQualificationData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__updateRating (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter._BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter._BattlePassPresenter - **INHERITS** -> comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSlides (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.slides (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addPlugin (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._removeChild (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onHidePlugin (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChild (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onSlideChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onShowPlugin (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updatePlugins (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._WIDGET_ALIAS (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._hasExtraChapter (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onBattlePassChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onSpaceCreate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onClick (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._preInitModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._savePresenterLastState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateOptional (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillLastSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onOffersUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getWidgetState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onPointsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getTimeLeft (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getAppearAnimationState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onAppearAnimationPlayed (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onSpaceCreate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._allBannersOnDisappear (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onBannerUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onEventsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._updateBanner (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._fillBannerModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._pickPendingAnimationIfExist (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._getEventEntries (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onEventClicked (Runtime class dictionary)