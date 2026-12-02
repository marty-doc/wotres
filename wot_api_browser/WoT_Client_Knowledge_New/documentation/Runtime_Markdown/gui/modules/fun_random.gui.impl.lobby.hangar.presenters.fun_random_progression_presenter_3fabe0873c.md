# fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter
- **Objects:** 62
- **Updated:** 2026-12-02 10:59:42

## Objects

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "FunProgressionWatcher", 
    "FunRandomOverlapCtrlMixin", 
    "FunRandomProgressionEntryPointModel", 
    "FunRandomProgressionPresenter", 
    "FunRandomProgressionTooltipView", 
    "R", 
    "TooltipPositionerMixin", 
    "ViewComponent", 
    "absolute_import", 
    "defineProgressionStatus", 
    "hasActiveProgression", 
    "packInfiniteProgressionStage", 
    "packInfiniteProgressionState", 
    "packProgressionActiveStage", 
    "packProgressionState", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomOverlapCtrlMixin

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomOverlapCtrlMixin._onVisibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomOverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "currentProgressionStage", 
    "getCurrentProgressionStageType", 
    "getProgressionStateType", 
    "onShowInfo", 
    "progressionState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.currentProgressionStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.getCurrentProgressionStageType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.getProgressionStateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.progressionState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.setDisabledProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FunRandomProgressionTooltipView__invalidateAll", 
    "_FunRandomProgressionTooltipView__invalidateTimer", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Security and Validation

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Security and Validation

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent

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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.defineProgressionStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.hasActiveProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.packInfiniteProgressionStage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.packInfiniteProgressionState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression, stateModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.packProgressionActiveStage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.packProgressionState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression, stateModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

## Relationships

- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._initChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.dependencies (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._setChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._registerChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._constructChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.prepare (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._getRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.dependents (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._getChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateTimer (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.progressionState (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.getCurrentProgressionStageType (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.getProgressionStateType (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.currentProgressionStage (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **INHERITS** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.setDisabledProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._rawUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._updateViewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomOverlapCtrlMixin - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomOverlapCtrlMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)