# gui.impl.lobby.tank_setup.dialogs.confirm_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.dialogs.confirm_dialog
- **Objects:** 121
- **Updated:** 2026-12-02 11:13:28

## Objects

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AmmunitionBuyBottomContent", 
    "AmmunitionBuyMainContent", 
    "AmmunitionBuyModel", 
    "BuyAndExchange", 
    "BuyAndExchangeStateEnum", 
    "ConfirmBottomContentType", 
    "ExchangeContentResult", 
    "FittingTypes", 
    "R", 
    "REQ_CRITERIA", 
    "TankSetupConfirmDialog", 
    "TankSetupConstants", 
    "TankSetupExitConfirmDialog", 
    "ViewSettings", 
    "ZERO_MONEY", 
    "_SECTION_TO_FITTING_TYPE", 
    "_logger", 
    "isFreeInstalling", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_AmmunitionBuyMainContent__filterCriteria", 
    "_AmmunitionBuyMainContent__lacksItem", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillItems", 
    "onLoading", 
    "updateFilter"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent._AmmunitionBuyMainContent__lacksItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent._fillItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent.updateFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterCriteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "dealPanel", 
    "getApplyForAllVehiclesByType", 
    "getDealPanelType", 
    "getMainContentType", 
    "getVehicleType", 
    "getWithRollback", 
    "mainContent", 
    "setApplyForAllVehiclesByType", 
    "setVehicleType", 
    "setWithRollback"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getApplyForAllVehiclesByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getMainContentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getWithRollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.mainContent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.setApplyForAllVehiclesByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.setWithRollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_BuyAndExchange__acceptShouldDisabled", 
    "_BuyAndExchange__exchange", 
    "_BuyAndExchange__getExchangePanelState", 
    "_BuyAndExchange__price", 
    "_BuyAndExchange__setLacksMoney", 
    "_BuyAndExchange__stateMachine", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyAccept", 
    "_buyNotRequiredAccept", 
    "_createExchangeContent", 
    "_exchangeComplete", 
    "_exchangeContent", 
    "_finalize", 
    "_getCurrentDialogState", 
    "_getStartStateByStats", 
    "_initialize", 
    "_needExchange", 
    "_needItemsForExchange", 
    "_onAcceptClicked", 
    "_onInventoryResync", 
    "_onLoading", 
    "_skipNeedExchangeState", 
    "_stateToContent", 
    "_transitToExchange", 
    "_updatePrice", 
    "createToolTipContent", 
    "stateChanged"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__acceptShouldDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__getExchangePanelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__setLacksMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lacksMoney, currencyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._buyAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._buyNotRequiredAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._createExchangeContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._exchangeComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._getCurrentDialogState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._getStartStateByStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._needExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._needItemsForExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._onAcceptClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._skipNeedExchangeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._stateToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._transitToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange.stateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchangeStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BUY_CONTENT", 
    "BUY_NOT_REQUIRED", 
    "CAN_NOT_BUY", 
    "EXCHANGE_CONTENT", 
    "EXCHANGE_IN_PROCESS", 
    "EXCHANGE_NOT_REQUIRED", 
    "GOLD_NOT_ENOUGH", 
    "NEED_EXCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchangeStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchangeStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ConfirmBottomContentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "SAVE_SLOTS_CONTENT", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ConfirmBottomContentType._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ConfirmBottomContentType"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ExchangeContentResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "INVALID_VALUE", 
    "IS_OK", 
    "SERVER_ERROR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ExchangeContentResult._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ExchangeContentResult"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.FittingTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "EQUIPMENT", 
    "MODULE", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "POST_PROGRESSION_MODIFICATION", 
    "POST_PROGRESSION_PAIR_MODIFICATION", 
    "SHELL", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.FittingTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.FittingTypes"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_TankSetupConfirmDialog__items", 
    "_TankSetupConfirmDialog__startState", 
    "_TankSetupConfirmDialog__totalPrice", 
    "_TankSetupConfirmDialog__vehicleInvID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyContent", 
    "_buyNotRequiredAccept", 
    "_exchangeComplete", 
    "_finalize", 
    "_initialize", 
    "_itemsType", 
    "_mainContent", 
    "_onInventoryResync", 
    "_onLoading", 
    "_stateToContent", 
    "_transitToExchange", 
    "items", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._buyNotRequiredAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._exchangeComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._stateToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._transitToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConstants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_TankSetupExitConfirmDialog__isChangedInInventory", 
    "_TankSetupExitConfirmDialog__isNeedToCheckCount", 
    "_TankSetupExitConfirmDialog__rollBack", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getAdditionalData", 
    "_onCancelClicked", 
    "_onInventoryResync", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isChangedInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isNeedToCheckCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._onCancelClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings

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

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.isFreeInstalling

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getApplyForAllVehiclesByType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.setApplyForAllVehiclesByType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.setWithRollback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getWithRollback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getMainContentType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.mainContent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ConfirmBottomContentType - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ConfirmBottomContentType - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ConfirmBottomContentType._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchangeStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchangeStateEnum - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchangeStateEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent - **INHERITS** -> gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent._fillItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent.updateFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent._AmmunitionBuyMainContent__lacksItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange.stateChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._buyAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__getExchangePanelState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._needItemsForExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._stateToContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._needExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._createExchangeContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._skipNeedExchangeState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._getStartStateByStats (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__setLacksMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._transitToExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._getCurrentDialogState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__exchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__acceptShouldDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._updatePrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ExchangeContentResult - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ExchangeContentResult - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ExchangeContentResult._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.FittingTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.FittingTypes - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.FittingTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog - **INHERITS** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isChangedInInventory (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isNeedToCheckCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._onCancelClicked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog - **INHERITS** -> gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._stateToContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._transitToExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent.update (Runtime class dictionary)