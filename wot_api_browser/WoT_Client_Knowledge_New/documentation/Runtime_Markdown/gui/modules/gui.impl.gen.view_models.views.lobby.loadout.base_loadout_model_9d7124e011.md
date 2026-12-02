# gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model
- **Objects:** 63
- **Updated:** 2026-12-02 11:08:31

## Objects

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/loadout/base_loadout_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseLoadoutModel", 
    "DealPanelModel", 
    "ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "dealPanel", 
    "getDealPanelType", 
    "onSlotAction"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "GENERAL", 
    "REPAIR", 
    "_initialize", 
    "getCanAccept", 
    "getCanCancel", 
    "getDealType", 
    "getDemountKitsCount", 
    "getIsAutoRenewalEnabled", 
    "getIsDisabled", 
    "getShowEliteXp", 
    "getTotalItemsInStorage", 
    "getTotalItemsInstalled", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "setCanAccept", 
    "setCanCancel", 
    "setDealType", 
    "setDemountKitsCount", 
    "setIsAutoRenewalEnabled", 
    "setIsDisabled", 
    "setShowEliteXp", 
    "setTotalItemsInStorage", 
    "setTotalItemsInstalled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.price_model.PriceModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getCanAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getCanCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getDealType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getDemountKitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getIsAutoRenewalEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getShowEliteXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getTotalItemsInStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getTotalItemsInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setCanAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setCanCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setDealType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setDemountKitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setIsAutoRenewalEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setShowEliteXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setTotalItemsInStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setTotalItemsInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel"
}

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

## Relationships

- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel.getDealPanelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel.dealPanel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **INHERITS** -> gui.impl.gen.view_models.common.price_model.PriceModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getTotalItemsInStorage (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getCanAccept (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setCanAccept (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setDemountKitsCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setTotalItemsInStorage (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getTotalItemsInstalled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setDealType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getDemountKitsCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setCanCancel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setIsAutoRenewalEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getDealType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setShowEliteXp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getIsAutoRenewalEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getCanCancel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.setTotalItemsInstalled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.DealPanelModel.getShowEliteXp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.ViewModel.commit (Runtime class dictionary)