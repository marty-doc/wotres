# comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress
- **Objects:** 88
- **Updated:** 2026-12-02 10:58:14

## Objects

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "Comp7QuestType", 
    "Comp7TokenQuestPacker", 
    "Comp7WeeklyMissionsProgressPresenter", 
    "Comp7WeeklyQuestPacker", 
    "Comp7WeeklyQuestProgressModel", 
    "Comp7WeeklyQuestsProgressModel", 
    "IComp7WeeklyQuestsController", 
    "IProgressionCategoryPresenter", 
    "R", 
    "ViewComponent", 
    "absolute_import", 
    "conditions", 
    "dependency", 
    "fillViewModelsArray", 
    "first", 
    "getBattleResults", 
    "getComp7QuestType", 
    "getComp7WeeklyQuestsCompleteToken", 
    "getReceivedTokensInfo", 
    "getWeeklyPBSBonusPacker", 
    "isComp7Quest", 
    "packQuestBonuses", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVITY", 
    "PERIODIC", 
    "RANKS", 
    "TOKENS", 
    "WEEKLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isVisible"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7TokenQuestPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7TokenQuestPacker.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7TokenQuestPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_Comp7WeeklyMissionsProgressPresenter__comp7WeeklyQuestsCtrl", 
    "_Comp7WeeklyMissionsProgressPresenter__getEarnedPoints", 
    "_Comp7WeeklyMissionsProgressPresenter__getNeededTokensCount", 
    "_Comp7WeeklyMissionsProgressPresenter__getNextTokenQuest", 
    "_Comp7WeeklyMissionsProgressPresenter__getTokenQuestProgress", 
    "_Comp7WeeklyMissionsProgressPresenter__packBonuses", 
    "_Comp7WeeklyMissionsProgressPresenter__packQuestModel", 
    "_Comp7WeeklyMissionsProgressPresenter__packUncompletedTokenQuestModel", 
    "_Comp7WeeklyMissionsProgressPresenter__updateModel", 
    "_Comp7WeeklyMissionsProgressPresenter__updateRewardsInTooltips", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTip", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getEarnedPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, pCur, pPrev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNeededTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNextTokenQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getTokenQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, pCur, pPrev, reset, complete, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packUncompletedTokenQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateRewardsInTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID, packedBonuses, packedTooltips)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_Comp7WeeklyQuestPacker__comp7Controller", 
    "_Comp7WeeklyQuestPacker__getQuestState", 
    "_Comp7WeeklyQuestPacker__hasSuitableVehicles", 
    "_Comp7WeeklyQuestPacker__isComp7Available", 
    "_Comp7WeeklyQuestPacker__isUnavailablePeriod", 
    "getData", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCurrentProgress", 
    "getDescription", 
    "getEarned", 
    "getIconKey", 
    "getId", 
    "getIsCompleted", 
    "getTotalProgress", 
    "setBonuses", 
    "setCurrentProgress", 
    "setDescription", 
    "setEarned", 
    "setIconKey", 
    "setId", 
    "setIsCompleted", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getWeeklyQuests", 
    "getWeeklyQuestsType", 
    "setWeeklyQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel.getWeeklyQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel.setWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IComp7WeeklyQuestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IComp7WeeklyQuestsController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IComp7WeeklyQuestsController"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.getBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.getComp7QuestType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.getComp7WeeklyQuestsCompleteToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.getReceivedTokensInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.getWeeklyPBSBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.isComp7Quest

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.packQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNextTokenQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getEarnedPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getTokenQuestProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNeededTokensCount (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packUncompletedTokenQuestModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packQuestModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateRewardsInTooltips (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setEarned (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getEarned (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setTotalProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setIconKey (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getIconKey (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getBonusesType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setCurrentProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getIsCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setIsCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getId (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getCurrentProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setId (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getTotalProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker.getData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel.setWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel.getWeeklyQuestsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.setEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._initChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._prepareChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.dependencies (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._setChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._registerChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._constructChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._removeChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._getRoot (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.dependents (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._getChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7TokenQuestPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7TokenQuestPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7TokenQuestPacker.getData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IComp7WeeklyQuestsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IComp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress - **IMPORTS** -> gui.server_events.conditions (Runtime module namespace reference)