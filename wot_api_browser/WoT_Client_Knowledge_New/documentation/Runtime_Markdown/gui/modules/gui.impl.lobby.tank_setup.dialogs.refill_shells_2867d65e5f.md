# gui.impl.lobby.tank_setup.dialogs.refill_shells

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.dialogs.refill_shells
- **Objects:** 69
- **Updated:** 2026-12-02 11:13:30

## Objects

### gui.impl.lobby.tank_setup.dialogs.refill_shells

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/dialogs/refill_shells.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BuyAndExchange", 
    "BuyAndExchangeStateEnum", 
    "ConfirmBottomContentType", 
    "ExchangeContentResult", 
    "ExitFromShellsConfirm", 
    "FittingTypes", 
    "ITEM_PRICE_ZERO", 
    "MultipleItemsContent", 
    "PriceBottomContent", 
    "R", 
    "RefillShells", 
    "RefillShellsModel", 
    "ViewSettings", 
    "typing"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__acceptShouldDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__getExchangePanelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__setLacksMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lacksMoney, currencyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._buyAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._buyNotRequiredAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._createExchangeContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._exchangeComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._getCurrentDialogState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._getStartStateByStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._needExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._needItemsForExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._onAcceptClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._skipNeedExchangeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._stateToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._transitToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange.stateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchangeStateEnum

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchangeStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchangeStateEnum"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ConfirmBottomContentType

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ConfirmBottomContentType._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ConfirmBottomContentType"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ExchangeContentResult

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ExchangeContentResult._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ExchangeContentResult"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExitFromShellsConfirm__rollBack", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getAdditionalData", 
    "_onCancelClicked", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm._onCancelClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.FittingTypes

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.FittingTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.FittingTypes"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_confirmedItemsPacker", 
    "_determineItemsType", 
    "_fillItems", 
    "_items", 
    "_itemsType", 
    "onLoading"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent._determineItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent._fillItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_PriceBottomContent__itemsCache", 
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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.R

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

**Additional Topics:** XML and Game Configuration, Ballistics and Shells, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_RefillShells__price", 
    "_RefillShells__shells", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyContent", 
    "_buyNotRequiredAccept", 
    "_exchangeComplete", 
    "_finalize", 
    "_initialize", 
    "_mainContent", 
    "_onInventoryResync", 
    "_onLoading", 
    "_stateToContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._buyNotRequiredAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._exchangeComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._stateToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "dealPanel", 
    "getDealPanelType", 
    "getMainContentType", 
    "getWithRollback", 
    "mainContent", 
    "setWithRollback"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.getMainContentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.getWithRollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.mainContent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.setWithRollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings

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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings"
}

## Relationships

- gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.mainContent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.setWithRollback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.getWithRollback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.getMainContentType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchangeStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchangeStateEnum - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchangeStateEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ConfirmBottomContentType - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ConfirmBottomContentType - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.ConfirmBottomContentType._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm - **INHERITS** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm._onCancelClicked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells - **INHERITS** -> gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._stateToContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange.stateChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._buyAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__getExchangePanelState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._needItemsForExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._stateToContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._needExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._createExchangeContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._skipNeedExchangeState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._getStartStateByStats (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__setLacksMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._transitToExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._getCurrentDialogState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__exchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__acceptShouldDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._updatePrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ExchangeContentResult - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ExchangeContentResult - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.ExchangeContentResult._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.FittingTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.FittingTypes - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.FittingTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent._fillItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent._determineItemsType (Runtime class dictionary)