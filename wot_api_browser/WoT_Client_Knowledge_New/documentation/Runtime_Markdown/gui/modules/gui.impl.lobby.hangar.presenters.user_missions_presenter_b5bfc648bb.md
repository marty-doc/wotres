# gui.impl.lobby.hangar.presenters.user_missions_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.user_missions_presenter
- **Objects:** 167
- **Updated:** 2026-12-02 11:12:14

## Objects

### gui.impl.lobby.hangar.presenters.user_missions_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BattlePassPresenter", 
    "EventBannersPresenter", 
    "IMissionsContainerService", 
    "INVALID_GROUP_INDEX", 
    "IUserMissionPlugin", 
    "IUserMissionWidgetService", 
    "QuestsPresenter", 
    "R", 
    "UserMissionsPluginModel", 
    "UserMissionsPresenter", 
    "UserMissionsSlideModel", 
    "UserMissionsWidgetModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "typing", 
    "umgConfigSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._fillLastSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, chapterID, points, level, rewards, rewardsHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, chapterID, points, limit, level, rewardsHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._getAppearAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, widgetState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._getWidgetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBattlePassExtraChapterSeen, isBattlePassHolidayChapterSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._hasExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBattlePassExtraChapterSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onBattlePassChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._preInitModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._savePresenterLastState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._updateOptional

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._allBannersOnDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._delayedUpdateAfterSpaceCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._fillBannerModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._getEventEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._onAppearAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._onBannerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._onEventClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._onEventsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._pickPendingAnimationIfExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bannerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._updateBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getSelectedSlide", 
    "getVisiblePlugins", 
    "isPluginVisible", 
    "onHidePlugin", 
    "onShowPlugin", 
    "onSlideChanged", 
    "setPluginVisibility"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService.getSelectedSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sliderId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService.getVisiblePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService.isPluginVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService.onSlideChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSlide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService.setPluginVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.INVALID_GROUP_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PLUGIN_DESTROY_DELAY", 
    "_missionsContainerService", 
    "_onUpdate", 
    "_pendingDestroyCallbackId", 
    "_performUpdate", 
    "cancelPendingUpdates", 
    "getDependencies", 
    "getPathToResource", 
    "getViewAlias", 
    "isPluginEnabled", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin._performUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.cancelPendingUpdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.getDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.isPluginEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "finalize", 
    "getVisibleGroups", 
    "isGroupVisible", 
    "onVisibleGroupsChanged", 
    "setGroupVisibility"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService.getVisibleGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService.isGroupVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService.setGroupVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter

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

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._getQuestFromEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._onChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._onMissionsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data, bonusPacker, sortKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.user_missions_presenter.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getDependencies", 
    "getDependenciesType", 
    "getUrl", 
    "setDependencies", 
    "setUrl"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel.getDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel.getDependenciesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel.getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel.setDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel.setUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groups, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._WIDGET_ALIAS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._addChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._onHidePlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._onShowPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._onSlideChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSlide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._updatePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._updateSlides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter.slides

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getWeight", 
    "setId", 
    "setWeight"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel.getWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel.setWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getPlugins", 
    "getPluginsType", 
    "getSelectedSlide", 
    "getSlides", 
    "getSlidesType", 
    "getVisibleGroups", 
    "getVisibleGroupsType", 
    "onSlideChanged", 
    "setPlugins", 
    "setSelectedSlide", 
    "setSlides", 
    "setVisibleGroups"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getPluginsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getSelectedSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getSlides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getSlidesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getVisibleGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getVisibleGroupsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.setPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.setSelectedSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.setSlides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.setVisibleGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent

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

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.user_missions_presenter.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService.getVisibleGroups (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService.finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService.isGroupVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionWidgetService.setGroupVisibility (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.setVisibleGroups (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getSlides (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getVisibleGroups (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.setSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getPlugins (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getVisibleGroupsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getPluginsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.setSlides (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.setPlugins (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsWidgetModel.getSlidesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel.getUrl (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel.getDependencies (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel.setUrl (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel.setDependencies (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPluginModel.getDependenciesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.cancelPendingUpdates (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.startListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin._onUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.getDependencies (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.isPluginEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin.stopListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IUserMissionPlugin._performUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService.finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService.getVisiblePlugins (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService.setPluginVisibility (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService.getSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService.onSlideChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.IMissionsContainerService.isPluginVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._getQuestFromEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._packBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._onMissionsChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._subscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._onChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._getModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel.setWeight (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel.getId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel.setId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsSlideModel.getWeight (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.user_missions_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.user_missions_presenter - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._addChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._updateSlides (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter.slides (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._addPlugin (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._removeChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._onHidePlugin (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._addChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._onSlideChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._onShowPlugin (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._updatePlugins (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._WIDGET_ALIAS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._hasExtraChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onBattlePassChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onSpaceCreate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onClick (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._preInitModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._savePresenterLastState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._updateOptional (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._fillLastSeen (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._getWidgetState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._getAppearAnimationState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._updateData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._fillModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._onSpaceCreate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._allBannersOnDisappear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._onBannerUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._onEventsUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._updateBanner (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._fillBannerModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._pickPendingAnimationIfExist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._getEventEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.EventBannersPresenter._onEventClicked (Runtime class dictionary)