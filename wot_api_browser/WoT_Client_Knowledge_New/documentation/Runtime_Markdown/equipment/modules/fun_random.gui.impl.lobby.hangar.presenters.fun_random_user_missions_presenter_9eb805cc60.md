# fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter
- **Objects:** 105
- **Updated:** 2026-12-02 10:59:43

## Objects

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_user_missions_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BattlePassPresenter", 
    "FunProgressionWatcher", 
    "FunRandomProgressionPresenter", 
    "FunRandomProgressionQuestsPresenter", 
    "FunRandomUserMissionsPresenter", 
    "QuestsPresenter", 
    "R", 
    "UserMissionsPresenter", 
    "_BattlePassPresenter", 
    "_QuestsPresenter", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter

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

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._createInProgressTooltipView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._fillLastSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, chapterID, points, level, rewards, rewardsHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, chapterID, points, limit, level, rewardsHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getAppearAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, widgetState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getWidgetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBattlePassExtraChapterSeen, isBattlePassHolidayChapterSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._hasExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._needToShowExtraIntro

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBattlePassExtraChapterSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onBattlePassChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onWidgetUnmounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._preInitModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._savePresenterLastState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._updateOptional

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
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
    "setDisabledProgression", 
    "showActiveProgressionPage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.setDisabledProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_FunRandomProgressionQuestsPresenter__onMarkAsViewed", 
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
    "setDisabledProgression", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._FunRandomProgressionQuestsPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter.setDisabledProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter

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
    "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter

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

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._getQuestFromEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._onChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._onMissionsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data, bonusPacker, sortKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, BigWorld Engine, Entities and Components, User Interface

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter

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

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groups, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._WIDGET_ALIAS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, XML and Game Configuration, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._addChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Detection and Visibility, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onHidePlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onShowPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onSlideChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSlide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._updatePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._updateSelectedSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._updateSlides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter.slides

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter._BattlePassPresenter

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
    "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter._QuestsPresenter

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
    "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
  ]
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

## Relationships

- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._getQuestFromEvent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._rawUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._packBonuses (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._unsubscribe (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._onMissionsChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._subscribe (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._onChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.isVisible (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._getModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._updateViewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._addChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._updateSlides (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter.slides (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._updateSelectedSlide (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._addPlugin (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._removeChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onHidePlugin (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._addChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onSlideChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onShowPlugin (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._updatePlugins (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._WIDGET_ALIAS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **INHERITS** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.setDisabledProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._rawUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._updateViewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter._BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter._QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._hasExtraChapter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onBattlePassChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._rawUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onSpaceCreate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._preInitModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._savePresenterLastState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._needToShowExtraIntro (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._fillViewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._updateOptional (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._fillLastSeen (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onOffersUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._updateViewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getWidgetState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onPointsUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getTimeLeft (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getAppearAnimationState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onWidgetUnmounted (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.isVisible (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._updateData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._fillModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **INHERITS** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter.setDisabledProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._rawUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._FunRandomProgressionQuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._updateViewModel (Runtime class dictionary)