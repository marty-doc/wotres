# gui.battle_results.presenters.battle_results_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.battle_results_sub_presenter
- **Objects:** 48
- **Updated:** 2026-12-02 11:04:32

## Objects

### gui.battle_results.presenters.battle_results_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BattleResultsSubPresenter", 
    "IBattleResultsService", 
    "SoftException", 
    "SubModelPresenter", 
    "UnexpectedViewModelException", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.presenters.battle_results_sub_presenter.UnexpectedViewModelException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

## Relationships

- gui.battle_results.presenters.battle_results_sub_presenter.UnexpectedViewModelException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.init (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.presenters.battle_results_sub_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.finalize (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_PROPERTY** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_PROPERTY** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.parentView (Runtime property descriptor)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.initialize (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.clear (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter - **DECLARES_METHOD** -> gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)