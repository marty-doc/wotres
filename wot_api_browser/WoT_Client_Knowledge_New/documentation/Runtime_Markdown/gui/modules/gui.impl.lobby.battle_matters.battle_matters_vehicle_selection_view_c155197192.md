# gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view
- **Objects:** 172
- **Updated:** 2026-12-02 11:10:35

## Objects

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_matters/battle_matters_vehicle_selection_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "BattleMattersFilterPopoverView", 
    "BattleMattersSelectableRewardManager", 
    "BattleMattersVehicleSelectionView", 
    "BattleMattersVehicleSelectionViewModel", 
    "BattleMattersVehiclesBonusUIPacker", 
    "GUI_NATIONS", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IBattleMattersController", 
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "NONE_INDEX", 
    "OrderedDict", 
    "R", 
    "VEHICLE_TYPES_ORDER", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "_NATIONS_KEY_NAME", 
    "_TYPES_KEY_NAME", 
    "_TYPES_ORDER", 
    "_onDialogConfirm", 
    "_showAwardView", 
    "_sortByName", 
    "_sortByNation", 
    "_sortByType", 
    "_sortVehicles", 
    "absolute_import", 
    "dependency", 
    "first", 
    "iteritems", 
    "itervalues", 
    "partial", 
    "showBattleMatters", 
    "showBattleMattersMainView", 
    "showBonusDelayedConfirmationDialog", 
    "showDelayedReward", 
    "showHangar", 
    "showOfferGiftVehiclePreview", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_BattleMattersFilterPopoverView__filters", 
    "_BattleMattersFilterPopoverView__updateCallback", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_changeVMValue", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_update", 
    "_updateFilter", 
    "onToggleFilter", 
    "updateFilterFromOutside", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._changeVMValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, valuesDict, valueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._updateFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.onToggleFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.updateFilterFromOutside

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SINGLE_GIFT_PROCESSOR", 
    "_battleMattersController", 
    "getBonusOffer", 
    "getTabTooltipData", 
    "isFeatureReward"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager._SINGLE_GIFT_PROCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.getBonusOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.isFeatureReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_BattleMattersVehicleSelectionView__filterPopover", 
    "_BattleMattersVehicleSelectionView__filters", 
    "_BattleMattersVehicleSelectionView__getIdByCD", 
    "_BattleMattersVehicleSelectionView__isFilterEmpty", 
    "_BattleMattersVehicleSelectionView__nationFit", 
    "_BattleMattersVehicleSelectionView__resetFilters", 
    "_BattleMattersVehicleSelectionView__savedCD", 
    "_BattleMattersVehicleSelectionView__selectableBonus", 
    "_BattleMattersVehicleSelectionView__typeFit", 
    "_BattleMattersVehicleSelectionView__vehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_battleMattersController", 
    "_comparisonBasket", 
    "_finalize", 
    "_getEvents", 
    "_itemsCache", 
    "_onLoading", 
    "_selectableBonusManager", 
    "_update", 
    "_updateVehicles", 
    "createPopOverContent", 
    "handleOnStateChanged", 
    "onCompareVehicle", 
    "onResetFilter", 
    "onShowVehicle", 
    "onUpdateFilter", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__getIdByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__isFilterEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__nationFit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__resetFilters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__typeFit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._selectableBonusManager

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._updateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.handleOnStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onCompareVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onResetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onShowVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onUpdateFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ARG_VEHICLE_ID", 
    "_initialize", 
    "getEndDate", 
    "getTotalVehiclesCount", 
    "getVehicles", 
    "getVehiclesType", 
    "onCompareVehicle", 
    "onGoBack", 
    "onResetFilter", 
    "onShowVehicle", 
    "setEndDate", 
    "setTotalVehiclesCount", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getTotalVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setTotalVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packVehicleBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.NONE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._NATIONS_KEY_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Nations

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._TYPES_KEY_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Types

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._onDialogConfirm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result, bonus, giftID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._showAwardView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._sortByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTuple)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._sortByNation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTuple)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._sortByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTuple)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view._sortVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showBattleMatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showBattleMattersMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showBonusDelayedConfirmationDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showDelayedReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Timers and Scheduling

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.showOfferGiftVehiclePreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getTotalVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getEndDate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setEndDate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionViewModel.setTotalVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.onToggleFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._updateFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView.updateFilterFromOutside (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersFilterPopoverView._changeVMValue (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.getBonusOffer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager._SINGLE_GIFT_PROCESSOR (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__resetFilters (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onCompareVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._selectableBonusManager (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__nationFit (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__typeFit (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onShowVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onResetFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._updateVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__isFilterEmpty (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.handleOnStateChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__getIdByCD (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_vehicle_selection_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)