# battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter
- **Objects:** 86
- **Updated:** 2026-12-02 10:57:46

## Objects

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleRoyaleOverlapCtrlMixin", 
    "BattleRoyaleProgressionPresenter", 
    "IBRProgressionOnTokensController", 
    "ProgressionModel", 
    "ProgressionStatus", 
    "ProgressionWidgetTooltipView", 
    "R", 
    "TooltipPositionerMixin", 
    "UserMissionChildPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "setEventInfo", 
    "showProgressionView"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleOverlapCtrlMixin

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleOverlapCtrlMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onProgressionAnimationCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onShowProgressionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.isFinished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.saveCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "eventInfo", 
    "getCurPoints", 
    "getEventInfoType", 
    "getIsCompleted", 
    "getLeaderBoardType", 
    "getPrevPoints", 
    "getPrevStage", 
    "getPrevStagePoints", 
    "getPrevStageProgress", 
    "getStage", 
    "getStagePoints", 
    "getStageProgress", 
    "getStatus", 
    "getTimeTillEnd", 
    "leaderBoard", 
    "onProgressionAnimationCompleted", 
    "setCurPoints", 
    "setIsCompleted", 
    "setPrevPoints", 
    "setPrevStage", 
    "setPrevStagePoints", 
    "setPrevStageProgress", 
    "setStage", 
    "setStagePoints", 
    "setStageProgress", 
    "setStatus", 
    "setTimeTillEnd", 
    "showProgression"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.eventInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getEventInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getLeaderBoardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevStagePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevStageProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStagePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStageProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getTimeTillEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.leaderBoard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevStagePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevStageProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStagePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStageProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setTimeTillEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionStatus"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ProgressionWidgetTooltipView__battleRoyale", 
    "_ProgressionWidgetTooltipView__brProgression", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.R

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.setEventInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.showProgressionView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (activeTab=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleOverlapCtrlMixin - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleOverlapCtrlMixin - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionStatus - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionStatus._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter - **INHERITS** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onShowProgressionClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onProgressionAnimationCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevStagePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevStage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevStageProgress (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getTimeTillEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStageProgress (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getLeaderBoardType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.leaderBoard (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getIsCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStageProgress (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setIsCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStagePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevStage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setTimeTillEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevStageProgress (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStagePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevStagePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getCurPoints (Runtime class dictionary)