# comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info
- **Objects:** 18
- **Updated:** 2026-12-02 10:58:14

## Objects

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/battle_info.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleInfoSubPresenter", 
    "Comp7BattleInfoModel", 
    "Comp7BattleInfoSubPresenter", 
    "FINISH_REASON", 
    "FairplayViolations", 
    "R", 
    "absolute_import", 
    "isDeserter", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel.getIsLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel.setIsLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FINISH_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DAMAGE_DEALT", 
    "DRAW_RESOLVED_REASONS", 
    "FIRST_KILL", 
    "SURVIVORS_LEFT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.FINISH_REASON", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.setViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.isDeserter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FINISH_REASON - **INHERITS** -> constants.FINISH_REASON (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FINISH_REASON - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.random.random_battle_info_model.RandomBattleInfoModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel.getIsLeave (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel.setIsLeave (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter - **INHERITS** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationsByType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.setViolationType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationType (Runtime class dictionary)