# holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter
- **Objects:** 175
- **Updated:** 2026-12-02 11:19:28

## Objects

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_economic_bonus_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AssignmentsState", 
    "EconomicBonusHelper", 
    "HOEconomicBonusPopover", 
    "HOEconomicBonusPresenter", 
    "HOEconomicBonusSimpleTooltip", 
    "HoEconomicBonusWidgetModel", 
    "HolidayOpsAtmospherePresenter", 
    "ICelebrityController", 
    "IGuiLoader", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "NyWidgetBonusTooltip", 
    "R", 
    "SyncDataKeys", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "getXpBonusNameByID", 
    "isBonusApplicable", 
    "replaceNoneKwargsModel", 
    "toPrettyCumulativeBonusValue", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.AssignmentsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getBackNavigationDescription"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin", 
    "holiday_ops.gui.impl.lobby.states.ChallengeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.AssignmentsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.AssignmentsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.AssignmentsState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.AssignmentsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_EconomicBonusHelper__getBonuses", 
    "_EconomicBonusHelper__getBonusesDataByCounter", 
    "_EconomicBonusHelper__itemsCache", 
    "getBonusesDataByToken", 
    "getBonusesDataInventory", 
    "getMaxBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper._EconomicBonusHelper__getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, counts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, counter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper.getBonusesDataByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper.getBonusesDataInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper.getMaxBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_HOEconomicBonusPopover__hoController", 
    "_HOEconomicBonusPopover__itemsCache", 
    "_HOEconomicBonusPopover__onDataUpdated", 
    "_HOEconomicBonusPopover__onEventStateChanged", 
    "_HOEconomicBonusPopover__onSelectBonus", 
    "_HOEconomicBonusPopover__systemMessages", 
    "_HOEconomicBonusPopover__updateEconomicBonus", 
    "_HOEconomicBonusPopover__updateSelectedBonus", 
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
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._HOEconomicBonusPopover__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keys, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._HOEconomicBonusPopover__onEventStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._HOEconomicBonusPopover__onSelectBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._HOEconomicBonusPopover__updateEconomicBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._HOEconomicBonusPopover__updateSelectedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_HOEconomicBonusPresenter__celebrityController", 
    "_HOEconomicBonusPresenter__guiLoader", 
    "_HOEconomicBonusPresenter__hoController", 
    "_HOEconomicBonusPresenter__itemsCache", 
    "_HOEconomicBonusPresenter__onCelebCompletedTokensUpdated", 
    "_HOEconomicBonusPresenter__onCurrentVehicleChanged", 
    "_HOEconomicBonusPresenter__onDataUpdated", 
    "_HOEconomicBonusPresenter__onGoToAssignments", 
    "_HOEconomicBonusPresenter__updateBonusError", 
    "_HOEconomicBonusPresenter__updateEconomicBonusValues", 
    "_HOEconomicBonusPresenter__updateSelectedBonus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onCelebCompletedTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onCurrentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keys, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onGoToAssignments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__updateBonusError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__updateEconomicBonusValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__updateSelectedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusSimpleTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusSimpleTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusSimpleTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusSimpleTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusSimpleTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getBonusError", 
    "getSelectedBonusName", 
    "getSelectedBonusValue", 
    "onGoToAssignments", 
    "setBonusError", 
    "setSelectedBonusName", 
    "setSelectedBonusValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel.getBonusError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel.getSelectedBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel.getSelectedBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel.setBonusError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel.setSelectedBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel.setSelectedBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getNextLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getReachedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "doActionByCelebActionToken", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onCelebActionTokenUpdated", 
    "onCelebCompletedTokensUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController.doActionByCelebActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController.getAllReceivedTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController.getAllTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController.getCompletedGuestQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController.isGuestQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController.isGuestQuestsCompletedFully

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController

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

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_NyWidgetBonusTooltip__tooltipState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip._NyWidgetBonusTooltip__tooltipState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.R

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

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.SyncDataKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent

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

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.getXpBonusNameByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xpBonusID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.isBonusApplicable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, maxReachedLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.toPrettyCumulativeBonusValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onCurrentVehicleChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__updateEconomicBonusValues (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__updateSelectedBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onGoToAssignments (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__onCelebCompletedTokensUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPresenter._HOEconomicBonusPresenter__updateBonusError (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.SyncDataKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel.getSelectedBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel.getBonusError (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel.setSelectedBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel.setBonusError (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel.setSelectedBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HoEconomicBonusWidgetModel.getSelectedBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.AssignmentsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.AssignmentsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.ChallengeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.AssignmentsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.AssignmentsState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.AssignmentsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.AssignmentsState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._HOEconomicBonusPopover__onEventStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._HOEconomicBonusPopover__updateSelectedBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._HOEconomicBonusPopover__onSelectBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._HOEconomicBonusPopover__updateEconomicBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusPopover._HOEconomicBonusPopover__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper.getBonusesDataInventory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper.getBonusesDataByToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper._EconomicBonusHelper__getBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper.getMaxBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusSimpleTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusSimpleTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusSimpleTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusSimpleTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.HOEconomicBonusSimpleTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.entitiesFactory (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.scale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.resourceManager (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.uiLogger (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.formatters (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.layoutManager (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.windowsManager (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.systemLocale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.IGuiLoader.tutorial (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.NyWidgetBonusTooltip._NyWidgetBonusTooltip__tooltipState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_economic_bonus_presenter.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)