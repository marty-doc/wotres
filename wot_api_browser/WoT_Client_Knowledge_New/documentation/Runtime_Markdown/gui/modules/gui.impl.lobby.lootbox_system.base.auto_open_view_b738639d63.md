# gui.impl.lobby.lootbox_system.base.auto_open_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.lootbox_system.base.auto_open_view
- **Objects:** 95
- **Updated:** 2026-12-02 11:12:25

## Objects

### gui.impl.lobby.lootbox_system.base.auto_open_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/lootbox_system/base/auto_open_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AutoOpenView", 
    "AutoOpenViewModel", 
    "AutoOpenWindow", 
    "IGoodiesCache", 
    "LOOTBOX_COMPENSATION_TOKEN_PREFIX", 
    "LOOTBOX_TOKEN_PREFIX", 
    "R", 
    "REWARDS_GROUP_NAME_RES", 
    "RewardsGroup", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "getGoodiesFilter", 
    "getItemsFilter", 
    "getTankmenFilter", 
    "getVehiclesFilter", 
    "isBattleBooster", 
    "isCrewBook", 
    "isOptionalDevice", 
    "noCompensation", 
    "packBonusGroups", 
    "showItemPreview"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_AutoOpenView__filterRewards", 
    "_AutoOpenView__getGroupsLayout", 
    "_AutoOpenView__goodiesCache", 
    "_AutoOpenView__onClose", 
    "_AutoOpenView__showPreview", 
    "_AutoOpenView__updateRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__filterRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__getGroupsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__showPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__updateRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getBoxesQuantity", 
    "getEventName", 
    "getRewardRows", 
    "getRewardRowsType", 
    "onClose", 
    "onPreview", 
    "setBoxesQuantity", 
    "setEventName", 
    "setRewardRows"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getBoxesQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getRewardRows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getRewardRowsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.setBoxesQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.setEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.setRewardRows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.LOOTBOX_COMPENSATION_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lbs_compensation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.LOOTBOX_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBox:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.auto_open_view.REWARDS_GROUP_NAME_RES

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

RewardsGroup(name, bonusTypes, bonuses, filterFuncs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusTypes", 
    "bonuses", 
    "filterFuncs", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new RewardsGroup object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new RewardsGroup object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.bonusTypes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.filterFuncs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Python API and Object Model

### gui.impl.lobby.lootbox_system.base.auto_open_view.createTooltipContentDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Python API and Object Model

### gui.impl.lobby.lootbox_system.base.auto_open_view.getGoodiesFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.auto_open_view.getItemsFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.getTankmenFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokens)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.lootbox_system.base.auto_open_view.getVehiclesFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.lootbox_system.base.auto_open_view.isBattleBooster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID, itemCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.lootbox_system.base.auto_open_view.isCrewBook

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.isOptionalDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.lootbox_system.base.auto_open_view.noCompensation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (info, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.packBonusGroups

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.auto_open_view.showItemPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__showPreview (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__onClose (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._getEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__filterRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__updateRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__getGroupsLayout (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getBoxesQuantity (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.setBoxesQuantity (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getRewardRowsType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.setRewardRows (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getRewardRows (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.bonusTypes (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup._make (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup._replace (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup._asdict (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.filterFuncs (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.name (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.bonuses (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)