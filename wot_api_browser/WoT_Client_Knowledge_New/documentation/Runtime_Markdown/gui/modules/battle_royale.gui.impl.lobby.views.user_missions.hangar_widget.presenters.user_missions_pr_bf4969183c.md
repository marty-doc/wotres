# battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter
- **Objects:** 105
- **Updated:** 2026-12-02 10:57:46

## Objects

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/user_missions_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BattlePassPresenter", 
    "BattleRoayaleQuestsPresenter", 
    "BattleRoyaleBattlePassInProgressTooltipView", 
    "BattleRoyaleEventShopPresenter", 
    "BattleRoyaleOverlapCtrlMixin", 
    "BattleRoyaleProgressionPresenter", 
    "BattleRoyaleUserMissionsPresenter", 
    "R", 
    "UserMissionsPresenter", 
    "_BattlePassPresenter", 
    "absolute_import"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._fillLastSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, chapterID, points, level, rewards, rewardsHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, chapterID, points, limit, level, rewardsHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getAppearAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, widgetState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getWidgetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBattlePassExtraChapterSeen, isBattlePassHolidayChapterSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._hasExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBattlePassExtraChapterSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onBattlePassChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._preInitModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._savePresenterLastState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._updateOptional

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "GROUP", 
    "_BattleRoayaleQuestsPresenter__battleResults", 
    "_BattleRoayaleQuestsPresenter__battleRoyale", 
    "_BattleRoayaleQuestsPresenter__brProgression", 
    "_BattleRoayaleQuestsPresenter__eventsCache", 
    "_BattleRoayaleQuestsPresenter__getAvailability", 
    "_BattleRoayaleQuestsPresenter__getQuests", 
    "_BattleRoayaleQuestsPresenter__getTimeLeft", 
    "_BattleRoayaleQuestsPresenter__handleBattleResultsPosted", 
    "_BattleRoayaleQuestsPresenter__hangarSpace", 
    "_BattleRoayaleQuestsPresenter__initModel", 
    "_BattleRoayaleQuestsPresenter__onMarkAsViewed", 
    "_BattleRoayaleQuestsPresenter__onMissionClick", 
    "_BattleRoayaleQuestsPresenter__onProgressSettingsChanged", 
    "_BattleRoayaleQuestsPresenter__onSpaceCreate", 
    "_BattleRoayaleQuestsPresenter__onSyncCompleted", 
    "_BattleRoayaleQuestsPresenter__onVehicleLoaded", 
    "_BattleRoayaleQuestsPresenter__refresh", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getModel", 
    "_getQuestFromEvent", 
    "_onLoading", 
    "_rawUpdate", 
    "createToolTipContent", 
    "hasDeferModelUpdate", 
    "isVisible", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__handleBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reusableInfo, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__initModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMissionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onProgressSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._getQuestFromEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.hasDeferModelUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleBattlePassInProgressTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleRoyaleBattlePassInProgressTooltipView__battleRoyaleController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_customBattleTypeIcon"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleBattlePassInProgressTooltipView._customBattleTypeIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleBattlePassInProgressTooltipView"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GROUP", 
    "_BattleRoyaleEventShopPresenter__battleRoyaleController", 
    "_BattleRoyaleEventShopPresenter__itemsCache", 
    "_BattleRoyaleEventShopPresenter__onOpenShop", 
    "_BattleRoyaleEventShopPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__onOpenShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter"
}

**Additional Topics:** Events and Handlers

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleOverlapCtrlMixin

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleOverlapCtrlMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GROUP", 
    "_BattleRoyaleProgressionPresenter__brProgression", 
    "_BattleRoyaleProgressionPresenter__onProgressionAnimationCompleted", 
    "_BattleRoyaleProgressionPresenter__onShowProgressionClick", 
    "_BattleRoyaleProgressionPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onProgressionAnimationCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onShowProgressionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BATTLE_ROYALE_WIDGET_ALIAS", 
    "_CHILDREN", 
    "_WIDGET_ALIAS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addChild"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter._BATTLE_ROYALE_WIDGET_ALIAS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter"
}

**Additional Topics:** XML and Game Configuration

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter._WIDGET_ALIAS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter"
}

**Additional Topics:** XML and Game Configuration

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter._addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.R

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

**Additional Topics:** XML and Game Configuration

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groups, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._WIDGET_ALIAS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

**Additional Topics:** XML and Game Configuration

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._addChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onHidePlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onShowPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onSlideChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSlide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._updatePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._updateSlides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter.slides

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createInProgressTooltipView"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter._createInProgressTooltipView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter"
}

## Relationships

- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter - **INHERITS** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._getCallbacks (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__onOpenShop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleOverlapCtrlMixin - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleOverlapCtrlMixin - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._addChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._updateSlides (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter.slides (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._addPlugin (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._removeChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onHidePlugin (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._addChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onSlideChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onShowPlugin (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._updatePlugins (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._WIDGET_ALIAS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleBattlePassInProgressTooltipView - **INHERITS** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleBattlePassInProgressTooltipView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleBattlePassInProgressTooltipView._customBattleTypeIcon (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter - **INHERITS** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onShowProgressionClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onProgressionAnimationCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **INHERITS** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onVehicleLoaded (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._getQuestFromEvent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onProgressSettingsChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._rawUpdate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__handleBattleResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSyncCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__initModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSpaceCreate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getTimeLeft (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.hasDeferModelUpdate (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.isVisible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getAvailability (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMissionClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._getModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__refresh (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter - **INHERITS** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._hasExtraChapter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onBattlePassChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._rawUpdate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onSpaceCreate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._preInitModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._savePresenterLastState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._fillViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._updateOptional (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._fillLastSeen (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onOffersUpdated (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._updateViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getWidgetState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onPointsUpdated (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getTimeLeft (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getAppearAnimationState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.isVisible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._updateData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._fillModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter._addChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter._WIDGET_ALIAS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter._BATTLE_ROYALE_WIDGET_ALIAS (Runtime class dictionary)