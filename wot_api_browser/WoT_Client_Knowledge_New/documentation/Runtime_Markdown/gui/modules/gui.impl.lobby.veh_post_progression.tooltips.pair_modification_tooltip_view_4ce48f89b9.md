# gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view
- **Objects:** 101
- **Updated:** 2026-12-02 11:14:01

## Objects

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/veh_post_progression/tooltips/pair_modification_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BasePairModificationTooltipView", 
    "BonusModel", 
    "BonusValueModel", 
    "BuyPriceModelBuilder", 
    "CfgPairModificationTooltipView", 
    "CmpPairModificationTooltipView", 
    "CmpPanelPairModificationTooltipView", 
    "IItemsCache", 
    "ModificationModel", 
    "PairModificationTooltipViewModel", 
    "PriceModelBuilder", 
    "R", 
    "StepState", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BasePairModificationTooltipView__fillModifications", 
    "_BasePairModificationTooltipView__fillModifiers", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getState", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._BasePairModificationTooltipView__fillModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifications, pairModification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._BasePairModificationTooltipView__fillModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, modifiers, modification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step, modificationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getLocaleName", 
    "getValues", 
    "getValuesType", 
    "setLocaleName", 
    "setValues"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.getLocaleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.getValuesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.setLocaleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.setValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MUL_VALUE", 
    "_initialize", 
    "getIsDebuff", 
    "getValue", 
    "getValueKey", 
    "getValueType", 
    "setIsDebuff", 
    "setValue", 
    "setValueKey", 
    "setValueType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getIsDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getValueKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setIsDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setValueKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder._createPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder.fillPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder.fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView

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
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getState", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step, modificationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPanelPairModificationTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPanelPairModificationTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPanelPairModificationTooltipView"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getPriceType", 
    "getRoleCategory", 
    "price", 
    "setRoleCategory"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.getRoleCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.setRoleCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIsPriceExist", 
    "getLevel", 
    "getModifiersType", 
    "getMoneyShortageType", 
    "getMultiStepType", 
    "getNameRes", 
    "getPriceType", 
    "getShowCTABlock", 
    "modifiers", 
    "moneyShortage", 
    "multiStep", 
    "price", 
    "setIsPriceExist", 
    "setLevel", 
    "setNameRes", 
    "setShowCTABlock"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getIsPriceExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getModifiersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getMoneyShortageType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getMultiStepType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getNameRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getShowCTABlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.moneyShortage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.multiStep

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setIsPriceExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setNameRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setShowCTABlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_getCurrencyIterator", 
    "clearPriceModel", 
    "fillPriceItemModel", 
    "fillPriceModel", 
    "fillPriceModelByItemPrice", 
    "getPriceModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder._createPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder._getCurrencyIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.clearPriceModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priceModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.fillPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.fillPriceModelByItemPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.getPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.StepState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AVAILABLEPURCHASE", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNAVAILABLELOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.StepState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.StepState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._BasePairModificationTooltipView__fillModifiers (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._getState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView._BasePairModificationTooltipView__fillModifications (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.getRoleCategory (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.price (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.setRoleCategory (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ModificationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CfgPairModificationTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.setValues (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.getValues (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.setLocaleName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.getLocaleName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusModel.getValuesType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPanelPairModificationTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPanelPairModificationTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPanelPairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder - **INHERITS** -> gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView._getState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setShowCTABlock (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getMoneyShortageType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.price (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setIsPriceExist (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getMultiStepType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.multiStep (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getIsPriceExist (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.modifiers (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.moneyShortage (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getModifiersType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getShowCTABlock (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.getNameRes (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setNameRes (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PairModificationTooltipViewModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.StepState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.StepState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.StepState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.clearPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.getPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.PriceModelBuilder.fillPriceModelByItemPrice (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getValueType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setValueKey (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getValueKey (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getIsDebuff (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.getValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setIsDebuff (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BonusValueModel.setValueType (Runtime class dictionary)