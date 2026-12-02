# comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info
- **Objects:** 16
- **Updated:** 2026-12-02 10:58:41

## Objects

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/battle_info.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BattleInfoSubPresenter", 
    "Comp7LightBattleInfoModel", 
    "Comp7LightBattleInfoSubPresenter", 
    "FairplayViolations", 
    "absolute_import", 
    "checkIfDeserter", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsLeave", 
    "setIsLeave"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.random.random_battle_info_model.RandomBattleInfoModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel.getIsLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel.setIsLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.setViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.checkIfDeserter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, fairplayViolation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.random.random_battle_info_model.RandomBattleInfoModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel.getIsLeave (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel.setIsLeave (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter - **INHERITS** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationsByType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.setViolationType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationType (Runtime class dictionary)