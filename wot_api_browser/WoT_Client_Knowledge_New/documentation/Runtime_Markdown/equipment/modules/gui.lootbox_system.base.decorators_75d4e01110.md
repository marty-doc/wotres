# gui.lootbox_system.base.decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.lootbox_system.base.decorators
- **Objects:** 72
- **Updated:** 2026-12-02 11:14:32

## Objects

### gui.lootbox_system.base.decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lootbox_system/base/decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BattlePassCoinTooltipView", 
    "BattlePassTalerTooltip", 
    "BoxCompensationTooltip", 
    "BoxRerollTooltip", 
    "BoxTooltip", 
    "GOODIE_VARIETY", 
    "GuaranteedRewardInfoTooltip", 
    "IGoodiesCache", 
    "IS_DEVELOPMENT", 
    "LootBoxCompensationTooltipTypes", 
    "LootBoxVehicleCompensationTooltipModel", 
    "MentoringLicenseTooltip", 
    "QuestBoosterTooltip", 
    "R", 
    "RandomNationalBonusTooltipView", 
    "StatisticsCategoryTooltipView", 
    "SystemMessages", 
    "TOOLTIPS_CONSTANTS", 
    "TYPE_CHECKING", 
    "VehicleCompensationTooltipContent", 
    "ViewSettings", 
    "backport", 
    "createBackportTooltipContent", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "onNotImplementedCall"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.BattlePassCoinTooltipView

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
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.BattlePassCoinTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.decorators.BattlePassCoinTooltipView"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Platform and System Integration

### gui.lootbox_system.base.decorators.BattlePassTalerTooltip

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
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.BattlePassTalerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.decorators.BattlePassTalerTooltip"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Platform and System Integration

### gui.lootbox_system.base.decorators.BoxCompensationTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.BoxRerollTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BoxRerollTooltip__lootBoxes", 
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

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.BoxRerollTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.BoxRerollTooltip"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.BoxRerollTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.decorators.BoxRerollTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.BoxTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.GOODIE_VARIETY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.GuaranteedRewardInfoTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_GuaranteedRewardInfoTooltip__lootBoxes", 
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

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Python API and Object Model

### gui.lootbox_system.base.decorators.GuaranteedRewardInfoTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.GuaranteedRewardInfoTooltip"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Python API and Object Model

### gui.lootbox_system.base.decorators.GuaranteedRewardInfoTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.decorators.GuaranteedRewardInfoTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.decorators.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Store and Purchases

### gui.lootbox_system.base.decorators.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.LootBoxCompensationTooltipTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BASE", 
    "CREW_SKINS", 
    "VEHICLE", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.LootBoxCompensationTooltipTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.LootBoxCompensationTooltipTypes"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setIsElite", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_compensation_tooltip_model.LootBoxCompensationTooltipModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.getVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.setVehicleLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.MentoringLicenseTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_MentoringLicenseTooltip__amount", 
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

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.MentoringLicenseTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.MentoringLicenseTooltip"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.MentoringLicenseTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.decorators.MentoringLicenseTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.QuestBoosterTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "boosterID", 
    "goodiesCache", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.QuestBoosterTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.QuestBoosterTooltip"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.QuestBoosterTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.decorators.QuestBoosterTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Platform and System Integration

### gui.lootbox_system.base.decorators.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.RandomNationalBonusTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_RandomNationalBonusTooltipView__icon", 
    "_RandomNationalBonusTooltipView__name", 
    "_RandomNationalBonusTooltipView__value", 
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

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.RandomNationalBonusTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.RandomNationalBonusTooltipView"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.RandomNationalBonusTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.decorators.RandomNationalBonusTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_StatisticsCategoryTooltipView__bonusesCategory", 
    "_StatisticsCategoryTooltipView__customization", 
    "_StatisticsCategoryTooltipView__eventName", 
    "_StatisticsCategoryTooltipView__itemsCache", 
    "_StatisticsCategoryTooltipView__lootBoxes", 
    "_StatisticsCategoryTooltipView__setBonuses", 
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

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView._StatisticsCategoryTooltipView__setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView"
}

**Additional Topics:** Statistics and Analytics, User Interface, Battle Modes and Scenarios, Platform and System Integration

### gui.lootbox_system.base.decorators.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.VehicleCompensationTooltipContent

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
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Vehicles

### gui.lootbox_system.base.decorators.VehicleCompensationTooltipContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.VehicleCompensationTooltipContent"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Vehicles

### gui.lootbox_system.base.decorators.VehicleCompensationTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.decorators.VehicleCompensationTooltipContent"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.ViewSettings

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

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Resources and Configuration

### gui.lootbox_system.base.decorators.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.decorators.ViewSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Resources and Configuration

### gui.lootbox_system.base.decorators.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.lootbox_system.base.decorators.ViewSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Resources and Configuration

### gui.lootbox_system.base.decorators.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.lootbox_system.base.decorators.ViewSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Resources and Configuration

### gui.lootbox_system.base.decorators.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.lootbox_system.base.decorators.ViewSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.decorators.ViewSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Resources and Configuration

### gui.lootbox_system.base.decorators.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.lootbox_system.base.decorators.ViewSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model, Resources and Configuration

### gui.lootbox_system.base.decorators.createBackportTooltipContent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.createTooltipContentDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### gui.lootbox_system.base.decorators.onNotImplementedCall

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callName, taskID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Python API and Object Model

## Relationships

- gui.lootbox_system.base.decorators.MentoringLicenseTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.lootbox_system.base.decorators.MentoringLicenseTooltip - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.MentoringLicenseTooltip._onLoading (Runtime class dictionary)
- gui.lootbox_system.base.decorators.MentoringLicenseTooltip - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.MentoringLicenseTooltip.viewModel (Runtime property descriptor)
- gui.lootbox_system.base.decorators.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.decorators.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.fini (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.clear (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.init (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.lootbox_system.base.decorators.IGoodiesCache - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.lootbox_system.base.decorators - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.lootbox_system.base.decorators - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.lootbox_system.base.decorators.RandomNationalBonusTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.lootbox_system.base.decorators.RandomNationalBonusTooltipView - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.RandomNationalBonusTooltipView.viewModel (Runtime property descriptor)
- gui.lootbox_system.base.decorators.RandomNationalBonusTooltipView - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.RandomNationalBonusTooltipView._onLoading (Runtime class dictionary)
- gui.lootbox_system.base.decorators.VehicleCompensationTooltipContent - **INHERITS** -> gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent (Runtime class __bases__)
- gui.lootbox_system.base.decorators.VehicleCompensationTooltipContent - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.VehicleCompensationTooltipContent._initialize (Runtime class dictionary)
- gui.lootbox_system.base.decorators.VehicleCompensationTooltipContent - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.VehicleCompensationTooltipContent.viewModel (Runtime property descriptor)
- gui.lootbox_system.base.decorators.BattlePassCoinTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.lootbox_system.base.decorators.BattlePassCoinTooltipView - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.BattlePassCoinTooltipView.viewModel (Runtime property descriptor)
- gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView._onLoading (Runtime class dictionary)
- gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView._StatisticsCategoryTooltipView__setBonuses (Runtime class dictionary)
- gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.StatisticsCategoryTooltipView.viewModel (Runtime property descriptor)
- gui.lootbox_system.base.decorators.BoxTooltip - **INHERITS** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase (Runtime class __bases__)
- gui.lootbox_system.base.decorators - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.lootbox_system.base.decorators.QuestBoosterTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.lootbox_system.base.decorators.QuestBoosterTooltip - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.QuestBoosterTooltip.viewModel (Runtime property descriptor)
- gui.lootbox_system.base.decorators.QuestBoosterTooltip - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.QuestBoosterTooltip._onLoading (Runtime class dictionary)
- gui.lootbox_system.base.decorators.BoxRerollTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.lootbox_system.base.decorators.BoxRerollTooltip - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.BoxRerollTooltip._onLoading (Runtime class dictionary)
- gui.lootbox_system.base.decorators.BoxRerollTooltip - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.BoxRerollTooltip.viewModel (Runtime property descriptor)
- gui.lootbox_system.base.decorators.BoxCompensationTooltip - **INHERITS** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase (Runtime class __bases__)
- gui.lootbox_system.base.decorators.GuaranteedRewardInfoTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.lootbox_system.base.decorators.GuaranteedRewardInfoTooltip - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.GuaranteedRewardInfoTooltip._onLoading (Runtime class dictionary)
- gui.lootbox_system.base.decorators.GuaranteedRewardInfoTooltip - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.GuaranteedRewardInfoTooltip.viewModel (Runtime property descriptor)
- gui.lootbox_system.base.decorators.LootBoxCompensationTooltipTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.lootbox_system.base.decorators.LootBoxCompensationTooltipTypes - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.LootBoxCompensationTooltipTypes._initialize (Runtime class dictionary)
- gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel - **INHERITS** -> gui.impl.gen.view_models.views.loot_box_compensation_tooltip_model.LootBoxCompensationTooltipModel (Runtime class __bases__)
- gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.setIsElite (Runtime class dictionary)
- gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.setVehicleType (Runtime class dictionary)
- gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.setVehicleLvl (Runtime class dictionary)
- gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel._initialize (Runtime class dictionary)
- gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.getVehicleName (Runtime class dictionary)
- gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.getIsElite (Runtime class dictionary)
- gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.getVehicleType (Runtime class dictionary)
- gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.getVehicleLvl (Runtime class dictionary)
- gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.LootBoxVehicleCompensationTooltipModel.setVehicleName (Runtime class dictionary)
- gui.lootbox_system.base.decorators.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.lootbox_system.base.decorators.ViewSettings - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.lootbox_system.base.decorators.ViewSettings - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.ViewSettings.layoutID (Runtime property descriptor)
- gui.lootbox_system.base.decorators.ViewSettings - **DECLARES_METHOD** -> gui.lootbox_system.base.decorators.ViewSettings.clear (Runtime class dictionary)
- gui.lootbox_system.base.decorators.ViewSettings - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.ViewSettings.flags (Runtime property descriptor)
- gui.lootbox_system.base.decorators.ViewSettings - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.ViewSettings.proxy (Runtime property descriptor)
- gui.lootbox_system.base.decorators.ViewSettings - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.ViewSettings.model (Runtime property descriptor)
- gui.lootbox_system.base.decorators.BattlePassTalerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.lootbox_system.base.decorators.BattlePassTalerTooltip - **DECLARES_PROPERTY** -> gui.lootbox_system.base.decorators.BattlePassTalerTooltip.viewModel (Runtime property descriptor)