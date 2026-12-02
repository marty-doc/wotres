# gui.impl.lobby.easy_tank_equip.cards.shells_card

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/gui.impl.lobby.easy_tank_equip.cards.shells_card
- **Objects:** 49
- **Updated:** 2026-12-02 11:11:56

## Objects

### gui.impl.lobby.easy_tank_equip.cards.shells_card

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/easy_tank_equip/cards/shells_card.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseCard", 
    "BasePreset", 
    "ShellsCard", 
    "ShellsPreset", 
    "ShellsPresetModel", 
    "ShellsPresetSlotModel", 
    "VehicleMechanicModel", 
    "fillVehicleMechanicModel", 
    "fillViewModelsArray", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._BaseCard__fillPresetsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._BaseCard__fillProposalModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onPresetsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onPricesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, balance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onSwitchPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.fillPresetModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.fillSlotInfoModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, slotInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.getPresetModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.updatePresetModelPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsCard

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsCard._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsCard"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShellsPreset__fillPresetItemsModels", 
    "_ShellsPreset__fillPresetSlotModel", 
    "fillPresetModel", 
    "getPresetModel"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset._ShellsPreset__fillPresetItemsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, presetInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset._ShellsPreset__fillPresetSlotModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, presetSlotInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset.fillPresetModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset.getPresetModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "getType", 
    "setItems", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model.PresetModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.getItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel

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
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.shell_ammunition_slot.ShellAmmunitionSlot"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel.getInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel.info

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MIN_SPECIAL_PRIORITY", 
    "_initialize", 
    "getHasVideo", 
    "getName", 
    "getPriority", 
    "getRank", 
    "setHasVideo", 
    "setName", 
    "setPriority", 
    "setRank"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getHasVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setHasVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.easy_tank_equip.cards.shells_card.fillVehicleMechanicModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicModel, mechanicItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.easy_tank_equip.cards.shells_card.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset - **INHERITS** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset._ShellsPreset__fillPresetSlotModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset._ShellsPreset__fillPresetItemsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.common.shell_ammunition_slot.ShellAmmunitionSlot (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel.info (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel.getInfoType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsCard - **INHERITS** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getPriority (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setRank (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getRank (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setHasVideo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setPriority (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getHasVideo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._BaseCard__fillProposalModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onPresetsUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onSelect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.viewModel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._BaseCard__fillPresetsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.updateModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.updatePresetModelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.fillSlotInfoModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model.PresetModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.setItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.getItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.getType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.getItemsType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.setType (Runtime class dictionary)