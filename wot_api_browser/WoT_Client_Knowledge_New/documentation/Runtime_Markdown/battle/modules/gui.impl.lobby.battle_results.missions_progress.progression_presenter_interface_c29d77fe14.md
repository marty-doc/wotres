# gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface
- **Objects:** 4
- **Updated:** 2026-12-02 11:10:52

## Objects

### gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/missions_progress/progression_presenter_interface.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Progression and Economy

## Relationships

- gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)