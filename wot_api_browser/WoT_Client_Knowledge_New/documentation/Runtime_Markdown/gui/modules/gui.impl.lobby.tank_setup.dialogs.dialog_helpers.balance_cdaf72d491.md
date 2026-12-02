# gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance
- **Objects:** 9
- **Updated:** 2026-12-02 11:13:28

## Objects

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/dialogs/dialog_helpers/balance.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CurrentBalanceModel", 
    "fillViewModelsArray", 
    "initBalance"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCurrencyType", 
    "getCurrencyValue", 
    "setCurrencyType", 
    "setCurrencyValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.getCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.getCurrencyValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.setCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.setCurrencyValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.initBalance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (balanceArray, currencies, itemsCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.setCurrencyValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.getCurrencyType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.setCurrencyType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.getCurrencyValue (Runtime class dictionary)