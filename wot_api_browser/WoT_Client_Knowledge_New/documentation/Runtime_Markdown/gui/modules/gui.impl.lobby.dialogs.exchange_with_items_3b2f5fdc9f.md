# gui.impl.lobby.dialogs.exchange_with_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dialogs.exchange_with_items
- **Objects:** 98
- **Updated:** 2026-12-02 11:11:48

## Objects

### gui.impl.lobby.dialogs.exchange_with_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dialogs/exchange_with_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BuyAndExchange", 
    "BuyAndExchangeBottomContentType", 
    "BuyAndExchangeStateEnum", 
    "ExchangeContentResult", 
    "ExchangeToBuyItems", 
    "ExchangeToUpgradeDevice", 
    "ExchangeWithItems", 
    "ExchangeWithItemsModel", 
    "MultipleItemsContent", 
    "MultipleItemsContentToUpgrade", 
    "R", 
    "REQ_CRITERIA", 
    "ViewSettings", 
    "ZERO_MONEY", 
    "_logger", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._BuyAndExchange__acceptShouldDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._BuyAndExchange__exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._BuyAndExchange__getExchangePanelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._BuyAndExchange__setLacksMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lacksMoney, currencyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._buyAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._buyNotRequiredAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._createExchangeContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._exchangeComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._getCurrentDialogState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._getStartStateByStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._needExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._needItemsForExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._onAcceptClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._skipNeedExchangeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._stateToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._transitToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange.stateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchangeBottomContentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEAL_PANEL", 
    "EXCHANGE_PANEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchangeBottomContentType._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchangeBottomContentType"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchangeStateEnum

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchangeStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchangeStateEnum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeContentResult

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeContentResult._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ExchangeContentResult"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeToBuyItems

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
    "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeToUpgradeDevice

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
    "_getContentClass"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeToUpgradeDevice._getContentClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ExchangeToUpgradeDevice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ExchangeWithItems__items", 
    "_ExchangeWithItems__totalPrice", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_exchangeComplete", 
    "_finalize", 
    "_getContentClass", 
    "_initialize", 
    "_mainContent", 
    "_onLoading", 
    "_stateToContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems._exchangeComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems._getContentClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems._stateToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
}

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getMainContentType", 
    "mainContent"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel.getMainContentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel.mainContent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent._determineItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent._fillItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContentToUpgrade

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
    "gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.R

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

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.exchange_with_items.ViewSettings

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

### gui.impl.lobby.dialogs.exchange_with_items.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ViewSettings"
}

### gui.impl.lobby.dialogs.exchange_with_items.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ViewSettings"
}

### gui.impl.lobby.dialogs.exchange_with_items.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ViewSettings"
}

### gui.impl.lobby.dialogs.exchange_with_items.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ViewSettings"
}

### gui.impl.lobby.dialogs.exchange_with_items.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ViewSettings"
}

### gui.impl.lobby.dialogs.exchange_with_items.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.exchange_with_items.ViewSettings"
}

### gui.impl.lobby.dialogs.exchange_with_items._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent._fillItems (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContent._determineItemsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeToUpgradeDevice - **INHERITS** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems (Runtime class __bases__)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeToUpgradeDevice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeToUpgradeDevice._getContentClass (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchangeStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchangeStateEnum - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchangeStateEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeToBuyItems - **INHERITS** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems (Runtime class __bases__)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange (Runtime class __bases__)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel.mainContent (Runtime property descriptor)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel.getMainContentType (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItemsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchangeBottomContentType - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchangeBottomContentType - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchangeBottomContentType._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange.stateChanged (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._buyAccept (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._BuyAndExchange__getExchangePanelState (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._needItemsForExchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._stateToContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._needExchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._createExchangeContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._skipNeedExchangeState (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._getStartStateByStats (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._BuyAndExchange__setLacksMoney (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._transitToExchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._getCurrentDialogState (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._BuyAndExchange__exchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._BuyAndExchange__acceptShouldDisabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.BuyAndExchange._updatePrice (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeContentResult - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeContentResult - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeContentResult._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems - **INHERITS** -> gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems._stateToContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems._getContentClass (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dialogs.exchange_with_items.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.exchange_with_items.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.exchange_with_items.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.exchange_with_items.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.exchange_with_items.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.exchange_with_items.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dialogs.exchange_with_items.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.exchange_with_items.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dialogs.exchange_with_items.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.exchange_with_items.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dialogs.exchange_with_items.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.exchange_with_items.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dialogs.exchange_with_items.MultipleItemsContentToUpgrade - **INHERITS** -> gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent (Runtime class __bases__)