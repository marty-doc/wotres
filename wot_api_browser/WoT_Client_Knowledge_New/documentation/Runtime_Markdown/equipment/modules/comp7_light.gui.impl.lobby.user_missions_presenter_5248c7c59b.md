# comp7_light.gui.impl.lobby.user_missions_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.user_missions_presenter
- **Objects:** 104
- **Updated:** 2026-12-02 10:58:45

## Objects

### comp7_light.gui.impl.lobby.user_missions_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/user_missions_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BattlePassPresenter", 
    "Comp7LightOverlapCtrlMixin", 
    "Comp7LightUserMissionsPresenter", 
    "EntryPointPresenter", 
    "ProgressionQuestsPresenter", 
    "QuestsPresenter", 
    "R", 
    "UserMissionsPresenter", 
    "_BattlePassPresenter", 
    "_QuestsPresenter", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter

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

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Timers and Scheduling

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillLastSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, chapterID, points, level, rewards, rewardsHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, chapterID, points, limit, level, rewardsHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getAppearAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, widgetState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getWidgetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBattlePassExtraChapterSeen, isBattlePassHolidayChapterSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._hasExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBattlePassExtraChapterSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onBattlePassChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Store and Purchases

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._preInitModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._savePresenterLastState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateOptional

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightOverlapCtrlMixin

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

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightOverlapCtrlMixin._onVisibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightOverlapCtrlMixin"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightUserMissionsPresenter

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

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightUserMissionsPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightUserMissionsPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_EntryPointPresenter__comp7LightController", 
    "_EntryPointPresenter__comp7LightProgressionController", 
    "_EntryPointPresenter__onAnimationEnd", 
    "_EntryPointPresenter__onEntryPointAnimationSeen", 
    "_EntryPointPresenter__onOpenProgression", 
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
    "comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Animation, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Animation, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onOpenProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_ProgressionQuestsPresenter__comp7LightController", 
    "_ProgressionQuestsPresenter__comp7LightProgressionController", 
    "_ProgressionQuestsPresenter__eventsCache", 
    "_ProgressionQuestsPresenter__onMarkAsViewed", 
    "_ProgressionQuestsPresenter__onOpenProgression", 
    "_ProgressionQuestsPresenter__updateBattleQuestData", 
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
    "comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__onOpenProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__updateBattleQuestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter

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

**Additional Topics:** Missions and Objectives, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getQuestFromEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onMissionsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data, bonusPacker, sortKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, BigWorld Engine, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios

### comp7_light.gui.impl.lobby.user_missions_presenter.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Missions and Objectives, Resources and Configuration

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter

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

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groups, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._WIDGET_ALIAS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, XML and Game Configuration, Missions and Objectives, Resources and Configuration

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** Detection and Visibility, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onHidePlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onShowPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onSlideChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSlide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updatePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSlides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.slides

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter._BattlePassPresenter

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
    "comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.user_missions_presenter._QuestsPresenter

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
    "comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin"
  ]
}

**Additional Topics:** Missions and Objectives, User Interface

## Relationships

- comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightUserMissionsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightUserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightUserMissionsPresenter._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **INHERITS** -> comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__updateBattleQuestData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._rawUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._updateViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__onOpenProgression (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getQuestFromEvent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._rawUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._packBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._unsubscribe (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onMissionsChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._subscribe (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.isVisible (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **INHERITS** -> comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onOpenProgression (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._rawUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._updateViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter._BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter._BattlePassPresenter - **INHERITS** -> comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter._QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter._QuestsPresenter - **INHERITS** -> comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightOverlapCtrlMixin - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightOverlapCtrlMixin - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._hasExtraChapter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onBattlePassChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._rawUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onSpaceCreate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._preInitModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._savePresenterLastState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateOptional (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillLastSeen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onOffersUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getWidgetState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onPointsUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getTimeLeft (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getAppearAnimationState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.isVisible (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSlides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.slides (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addPlugin (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._removeChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onHidePlugin (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onSlideChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onShowPlugin (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updatePlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._WIDGET_ALIAS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getChildComponents (Runtime class dictionary)