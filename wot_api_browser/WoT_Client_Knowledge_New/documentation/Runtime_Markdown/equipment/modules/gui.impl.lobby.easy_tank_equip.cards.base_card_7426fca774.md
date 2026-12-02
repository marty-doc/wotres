# gui.impl.lobby.easy_tank_equip.cards.base_card

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.easy_tank_equip.cards.base_card
- **Objects:** 56
- **Updated:** 2026-12-02 11:11:55

## Objects

### gui.impl.lobby.easy_tank_equip.cards.base_card

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseCard", 
    "BasePreset", 
    "EasyTankEquipBuyPriceModelBuilder", 
    "PresetModel", 
    "PriceModelBuilder", 
    "SubModelPresenter", 
    "replaceNoneKwargsModel", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseCard__fillPresetsModels", 
    "_BaseCard__fillProposalModel", 
    "_getEvents", 
    "_getPreset", 
    "_onPresetsUpdated", 
    "_onPricesUpdated", 
    "_onSelect", 
    "_onSwitchPreset", 
    "finalize", 
    "initialize", 
    "updateModel", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._BaseCard__fillPresetsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._BaseCard__fillProposalModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onPresetsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onPricesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, balance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onSwitchPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fillPresetModel", 
    "fillSlotInfoModel", 
    "getPresetModel", 
    "updatePresetModelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.fillPresetModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.fillSlotInfoModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, slotInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.getPresetModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.updatePresetModelPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.EasyTankEquipBuyPriceModelBuilder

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.EasyTankEquipBuyPriceModelBuilder._getCurrencyIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.EasyTankEquipBuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getDisableReason", 
    "getInstalled", 
    "getInstalledItemsCount", 
    "getPriceType", 
    "getStoredItemsCount", 
    "price", 
    "setDisableReason", 
    "setInstalled", 
    "setInstalledItemsCount", 
    "setStoredItemsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getDisableReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getInstalledItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getStoredItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setDisableReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setInstalledItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setStoredItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder._createPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder._getCurrencyIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.clearPriceModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priceModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.fillPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.fillPriceModelByItemPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.getPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.base_card.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

## Relationships

- gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.updatePresetModelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.fillSlotInfoModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._BaseCard__fillProposalModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onPresetsUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onSelect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.viewModel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._BaseCard__fillPresetsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.updateModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.clearPriceModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.getPriceModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.fillPriceModelByItemPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.EasyTankEquipBuyPriceModelBuilder - **INHERITS** -> gui.impl.wrappers.user_compound_price_model.BuyPriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.base_card.EasyTankEquipBuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.EasyTankEquipBuyPriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setDisableReason (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getInstalledItemsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setInstalledItemsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.price (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getDisableReason (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getStoredItemsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setStoredItemsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel._initialize (Runtime class dictionary)