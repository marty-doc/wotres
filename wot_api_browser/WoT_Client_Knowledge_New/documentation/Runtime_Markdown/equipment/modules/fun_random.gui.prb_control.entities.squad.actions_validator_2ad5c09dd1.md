# fun_random.gui.prb_control.entities.squad.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.prb_control.entities.squad.actions_validator
- **Objects:** 47
- **Updated:** 2026-12-02 10:59:51

## Objects

### fun_random.gui.prb_control.entities.squad.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_FUN", 
    "BalancedSquadSlotsValidator", 
    "BalancedSquadVehiclesValidator", 
    "FunRandomActionsValidator", 
    "FunSubModesWatcher", 
    "SquadActionsValidator", 
    "SquadPrimeTimeValidator", 
    "SquadRestrictionsVehiclesValidator", 
    "SquadVehiclesValidator", 
    "_FunRandomSquadStateValidator", 
    "_FunRandomSquadVehicleValidator", 
    "absolute_import", 
    "hasDesiredSubMode"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Security and Validation

### fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator"
}

**Additional Topics:** User Interface, Security and Validation

### fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadVehiclesValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadVehiclesValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator"
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator"
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator"
}

**Additional Topics:** Entities and Components, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator"
}

**Additional Topics:** User Interface, Security and Validation

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehiclesInfo"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getController"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator"
}

**Additional Topics:** Entities and Components, User Interface

### fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_isVehicleSuitableForMode"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator._isVehicleSuitableForMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.prb_control.entities.squad.actions_validator.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

## Relationships

- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator._validate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadVehiclesValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadVehiclesValidator._validate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator - **INHERITS** -> gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadStateValidator._getController (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator._validate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator._getController (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator._createStateValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator._createSlotsValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.FunRandomActionsValidator._createVehiclesValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator._validate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator._FunRandomSquadVehicleValidator._isVehicleSuitableForMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)