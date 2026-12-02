# gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model
- **Objects:** 75
- **Updated:** 2026-12-02 11:09:18

## Objects

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_base_view_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BonusesModel", 
    "Enum", 
    "PostProgressionBaseViewModel", 
    "PostProgressionGridModel", 
    "ProgressionAvailability", 
    "ProgressionState", 
    "ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "getTitle", 
    "setItems", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel.getItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getGridType", 
    "getPersistentBonusesType", 
    "getProgressionAvailability", 
    "getProgressionState", 
    "getVehicleRole", 
    "grid", 
    "onViewRendered", 
    "persistentBonuses", 
    "setProgressionAvailability", 
    "setProgressionState", 
    "setVehicleRole"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.getGridType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.getPersistentBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.getProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.getVehicleRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.grid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.persistentBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.setProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.setProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.setVehicleRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getMainSelectedIdx", 
    "getMainSteps", 
    "getMainStepsType", 
    "getMultiSteps", 
    "getMultiStepsType", 
    "onMainStepActionClick", 
    "onMainStepSelectClick", 
    "onMultiStepActionClick", 
    "onMultiStepSelectClick", 
    "onPrebattleSwitchToggleClick", 
    "setMainSelectedIdx", 
    "setMainSteps", 
    "setMultiSteps"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.getMainSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.getMainSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.getMainStepsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.getMultiSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.getMultiStepsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.setMainSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.setMainSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.setMultiSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ProgressionAvailability

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AVAILABLE", 
    "UNAVAILABLEBATTLE", 
    "UNAVAILABLEBREAKER", 
    "UNAVAILABLEBROKEN", 
    "UNAVAILABLEELITE", 
    "UNAVAILABLEFORMATION", 
    "UNAVAILABLEPURCHASE", 
    "UNAVAILABLERENT", 
    "UNAVAILABLERENTOVER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ProgressionAvailability._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ProgressionAvailability"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FINAL", 
    "INITIAL", 
    "TRANSITIONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ProgressionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ProgressionState"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel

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

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Store and Purchases

## Relationships

- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.setMultiSteps (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.getMainStepsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.getMainSteps (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.setMainSteps (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.getMultiStepsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.setMainSelectedIdx (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.getMultiSteps (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionGridModel.getMainSelectedIdx (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.Enum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.getPersistentBonusesType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.getProgressionAvailability (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.setProgressionState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.setVehicleRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.persistentBonuses (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.setProgressionAvailability (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.grid (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.getGridType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.getVehicleRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel.getProgressionState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ProgressionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ProgressionState - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ProgressionState._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel.setItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel.getItems (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel.setTitle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel.getItemsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel.getTitle (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.BonusesModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ProgressionAvailability - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ProgressionAvailability - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.ProgressionAvailability._member_type_ (Runtime class dictionary)