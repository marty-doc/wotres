# gui.impl.lobby.battle_results.submodel_presenters.battle_info

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.submodel_presenters.battle_info
- **Objects:** 28
- **Updated:** 2026-12-02 11:10:56

## Objects

### gui.impl.lobby.battle_results.submodel_presenters.battle_info

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_info.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleInfoSubPresenter", 
    "BattleResultsSubPresenter", 
    "PLAYER_TEAM_RESULT", 
    "RandomBattleInfoModel", 
    "_RECORD", 
    "getArenaNameStr", 
    "getRegularFinishResultResource", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter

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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_battleResults", 
    "addSubPresenter", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "getBattleResults", 
    "getViewModelType", 
    "initialize", 
    "packBattleResults", 
    "removeSubPacker"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.PLAYER_TEAM_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getArenaGuiType", 
    "getCommendationsReceived", 
    "getFinishReason", 
    "getFinishReasonClarification", 
    "setArenaGuiType", 
    "setCommendationsReceived", 
    "setFinishReason", 
    "setFinishReasonClarification"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.battle_info_model.BattleInfoModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getCommendationsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getFinishReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getFinishReasonClarification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setCommendationsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setFinishReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setFinishReasonClarification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info._RECORD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.getArenaNameStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.getRegularFinishResultResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (finishReason, teamResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.PLAYER_TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.battle_info_model.BattleInfoModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setCommendationsReceived (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setArenaGuiType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setFinishReason (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setFinishReasonClarification (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getFinishReasonClarification (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getFinishReason (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getCommendationsReceived (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getArenaGuiType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info._RECORD - **INHERITS** -> __builtin__.object (Runtime class __bases__)