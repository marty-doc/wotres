# gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view
- **Objects:** 51
- **Updated:** 2026-12-02 11:14:01

## Objects

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/veh_post_progression/tooltips/role_slot_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseFeatureTooltipView", 
    "BuyPriceModelBuilder", 
    "IItemsCache", 
    "PriceModelBuilder", 
    "R", 
    "RoleModel", 
    "RoleSlotTooltipView", 
    "RoleSlotTooltipViewModel", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_postProgressionVehicle", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView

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

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder._createPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder.fillPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder.fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache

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

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder._createPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder._getCurrencyIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.clearPriceModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priceModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.fillPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.fillPriceModelByItemPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.getPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Progression and Economy, Resources and Configuration

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getRole", 
    "setId", 
    "setRole"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.getRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.setRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_RoleSlotTooltipView__fillRole", 
    "_RoleSlotTooltipView__fillRolesData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView._RoleSlotTooltipView__fillRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleModel, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView._RoleSlotTooltipView__fillRolesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "chosenRole", 
    "getAvailableRoles", 
    "getAvailableRolesType", 
    "getChosenRoleType", 
    "getMoneyShortageType", 
    "getPriceType", 
    "getSlots", 
    "getSlotsType", 
    "moneyShortage", 
    "price", 
    "setAvailableRoles", 
    "setSlots"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.tooltip.feature_tooltip_view_model.FeatureTooltipViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.chosenRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getAvailableRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getAvailableRolesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getChosenRoleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getMoneyShortageType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.moneyShortage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.setAvailableRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BaseFeatureTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.getId (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.setRole (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.setId (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleModel.getRole (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder - **INHERITS** -> gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView._RoleSlotTooltipView__fillRolesData (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipView._RoleSlotTooltipView__fillRole (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.post_progression.tooltip.feature_tooltip_view_model.FeatureTooltipViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getAvailableRoles (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.price (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getMoneyShortageType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getAvailableRolesType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.setAvailableRoles (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.chosenRole (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.moneyShortage (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getChosenRoleType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.RoleSlotTooltipViewModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.clearPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.getPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.PriceModelBuilder.fillPriceModelByItemPrice (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.role_slot_tooltip_view - **IMPORTS** -> typing (Runtime module namespace reference)