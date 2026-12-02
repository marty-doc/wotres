# gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel
- **Objects:** 45
- **Updated:** 2026-12-02 11:11:59

## Objects

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseDealPanel", 
    "Currency", 
    "EasyTankEquipBottomContent", 
    "EasyTankEquipBuyPriceModelBuilder", 
    "EasyTankEquipDealPanel", 
    "ProposalType", 
    "SubModelPresenter", 
    "TYPE_CHECKING", 
    "ZERO_MONEY", 
    "canBuyWithGoldExchange"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_IN_STORAGE", 
    "_MONEY", 
    "_ON_VEHICLE_IN_SETUP", 
    "_itemsCache", 
    "_updateDisabled", 
    "addItem", 
    "removeItem", 
    "updateAutoRenewalState", 
    "updateDealPanelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel._updateDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.updateAutoRenewalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, interactor, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.updateDealPanelPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, items, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_EasyTankEquipBottomContent__getSelectedPresets", 
    "finalize", 
    "getTotalPrice", 
    "initialize", 
    "update", 
    "updatePrices"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent._EasyTankEquipBottomContent__getSelectedPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.updatePrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBuyPriceModelBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCurrencyIterator"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.BuyPriceModelBuilder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBuyPriceModelBuilder._getCurrencyIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_DEFAULT_PRICES", 
    "_DEF_PRICE", 
    "_DISCOUNT", 
    "_IN_TANK", 
    "_KITS", 
    "_fillDealPanelPrice", 
    "_prices", 
    "_updateDisabled", 
    "addItem", 
    "getTotalPrice", 
    "updateDealPanelPrice", 
    "updatePrices"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel._fillDealPanelPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel._updateDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.updateDealPanelPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, presets, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.updatePrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.ProposalType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CONSUMABLES", 
    "CREW", 
    "NONE", 
    "OPT_DEVICES", 
    "SHELLS", 
    "STYLES", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.ProposalType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.ProposalType"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.canBuyWithGoldExchange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.updatePrices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.getTotalPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel._fillDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.ProposalType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.ProposalType - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.ProposalType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBuyPriceModelBuilder - **INHERITS** -> gui.impl.wrappers.user_compound_price_model.BuyPriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBuyPriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.getTotalPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.updatePrices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent._EasyTankEquipBottomContent__getSelectedPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createPopOverContent (Runtime class dictionary)