# fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model
- **Objects:** 11
- **Updated:** 2026-12-02 10:59:29

## Objects

### fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_mode_state_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FunRandomModeStateModel", 
    "ModeStateModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "MODE_ID", 
    "_initialize", 
    "getAssetsPointer", 
    "getSubModeAssetsPointer", 
    "setAssetsPointer", 
    "setSubModeAssetsPointer"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.hangar.mode_state_model.ModeStateModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel.getAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel.getSubModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel.setAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel.setSubModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getHasSuitableVehicles", 
    "setHasSuitableVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel.getHasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel.setHasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

## Relationships

- fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel - **DECLARES_METHOD** -> fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel.setHasSuitableVehicles (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel - **DECLARES_METHOD** -> fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel.getHasSuitableVehicles (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel - **DECLARES_METHOD** -> fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.ModeStateModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.hangar.mode_state_model.ModeStateModel (Runtime class __bases__)
- fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel - **DECLARES_METHOD** -> fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel.setSubModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel - **DECLARES_METHOD** -> fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel.setAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel - **DECLARES_METHOD** -> fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel - **DECLARES_METHOD** -> fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel.getSubModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel - **DECLARES_METHOD** -> fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_mode_state_model.FunRandomModeStateModel.getAssetsPointer (Runtime class dictionary)