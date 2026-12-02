# gui.impl.lobby.easy_tank_equip.cards.opt_devices_card

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.easy_tank_equip.cards.opt_devices_card
- **Objects:** 54
- **Updated:** 2026-12-02 11:11:56

## Objects

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/easy_tank_equip/cards/opt_devices_card.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseCard", 
    "BasePreset", 
    "ItemHighlightTypes", 
    "OptDevicesCard", 
    "OptDevicesPreset", 
    "OptDevicesPresetModel", 
    "OptDevicesPresetSlotModel", 
    "R", 
    "SpecializationModel", 
    "TYPE_CHECKING", 
    "getCategoriesMask"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard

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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._BaseCard__fillPresetsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._BaseCard__fillProposalModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onPresetsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onPricesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, balance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onSwitchPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset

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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.fillPresetModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.fillSlotInfoModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, slotInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.getPresetModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.updatePresetModelPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.ItemHighlightTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.ItemHighlightTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.ItemHighlightTypes"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesCard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getPreset"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesCard._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesCard"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OptDevicesPreset__fillPresetItemsModels", 
    "_OptDevicesPreset__fillPresetSlotModel", 
    "_OptDevicesPreset__updateOverlayAspects", 
    "_OptDevicesPreset__updateSpecializations", 
    "fillPresetModel", 
    "getPresetModel"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__fillPresetItemsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, presetInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__fillPresetSlotModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, presetSlotInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__updateOverlayAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, presetSlotOptDevice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__updateSpecializations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, presetSlotOptDevice, slotData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset.fillPresetModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset.getPresetModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getDemountKitsCount", 
    "getItems", 
    "getItemsType", 
    "getType", 
    "setDemountKitsCount", 
    "setItems", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model.PresetModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getDemountKitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.setDemountKitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getInfoType", 
    "info"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.opt_device_ammunition_slot.OptDeviceAmmunitionSlot"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel.getInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel.info

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EMPTY", 
    "_initialize", 
    "getIsClickable", 
    "getIsCorrect", 
    "getName", 
    "setIsClickable", 
    "setIsCorrect", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.getIsClickable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.getIsCorrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.setIsClickable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.setIsCorrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.getCategoriesMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (categories)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.setName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.setIsClickable (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.getName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.getIsClickable (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.setIsCorrect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.getIsCorrect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.ItemHighlightTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.ItemHighlightTypes - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset - **INHERITS** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__fillPresetSlotModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__fillPresetItemsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__updateSpecializations (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__updateOverlayAspects (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._BaseCard__fillProposalModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onPresetsUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onSelect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.viewModel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._BaseCard__fillPresetsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.updateModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.common.opt_device_ammunition_slot.OptDeviceAmmunitionSlot (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel.info (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel.getInfoType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.updatePresetModelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.fillSlotInfoModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesCard - **INHERITS** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model.PresetModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.setItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.setDemountKitsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getDemountKitsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getItemsType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.setType (Runtime class dictionary)