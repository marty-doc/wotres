# gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Missions and Objectives
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress
- **Objects:** 163
- **Updated:** 2026-12-02 11:10:50

## Objects

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "BattleQuestUIDataPacker", 
    "CommonBattleQuestProgressModel", 
    "CommonBattleQuestsProgressModel", 
    "CommonBattleQuestsProgressPresenter", 
    "EventStatus", 
    "ExtendedTextTooltip", 
    "IEventsCache", 
    "IProgressionCategoryPresenter", 
    "MAX_BONUS_LIMIT", 
    "R", 
    "TokenUIDataPacker", 
    "TooltipData", 
    "ViewComponent", 
    "args2params", 
    "conditions", 
    "constants", 
    "dependency", 
    "getBattleResults", 
    "getDefaultBonusPacker", 
    "getReceivedTokensInfo", 
    "packBonusesWithTokensConvertionIfCompleted", 
    "showBattleQuest", 
    "time_utils"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BackportTooltipWindow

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

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getBonusPacker", 
    "_packBonusConds", 
    "_packBonuses", 
    "_packDefaultConds", 
    "_packModel", 
    "_packPostBattleConds", 
    "getTooltipData", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.EventUIDataPacker"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packBonusConds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packDefaultConds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packPostBattleConds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getAvailable", 
    "getCurrentCompletionCount", 
    "getDefaultMaxCompletionCount", 
    "getGuiDisabled", 
    "getHidden", 
    "getIcon", 
    "getMaxCompletionCount", 
    "getNavigationEnabled", 
    "setAvailable", 
    "setCurrentCompletionCount", 
    "setDefaultMaxCompletionCount", 
    "setGuiDisabled", 
    "setHidden", 
    "setIcon", 
    "setMaxCompletionCount", 
    "setNavigationEnabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.quest_model.QuestModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getCurrentCompletionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getDefaultMaxCompletionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getGuiDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getMaxCompletionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getNavigationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setCurrentCompletionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setDefaultMaxCompletionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setGuiDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setMaxCompletionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setNavigationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getCommonQuests", 
    "getCommonQuestsType", 
    "onNavigate", 
    "setCommonQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel.getCommonQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel.getCommonQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel.setCommonQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CommonBattleQuestsProgressPresenter__createModel", 
    "_CommonBattleQuestsProgressPresenter__eventsCache", 
    "_CommonBattleQuestsProgressPresenter__getTooltipData", 
    "_CommonBattleQuestsProgressPresenter__onEventsUpdate", 
    "_CommonBattleQuestsProgressPresenter__onNavigate", 
    "_CommonBattleQuestsProgressPresenter__setQuestNavigationStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, pCur, pPrev, isCompleted, questTokensConvertion, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onEventsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__setQuestNavigationStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, questModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.EventStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "DONE", 
    "LOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.EventStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.EventStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.MAX_BONUS_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TokenUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.EventUIDataPacker"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TokenUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TokenUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent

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

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.getBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.getDefaultBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.getReceivedTokensInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.packBonusesWithTokensConvertionIfCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pCur, model, event, questTokensConvertion, questTokensCount, tooltipData, bonusPacker, complete)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.showBattleQuest

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TokenUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TokenUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TokenUIDataPacker.pack (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.quest_model.QuestModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getDefaultMaxCompletionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setDefaultMaxCompletionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setHidden (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setGuiDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getHidden (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setMaxCompletionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getGuiDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getMaxCompletionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setCurrentCompletionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getCurrentCompletionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packPostBattleConds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packBonusConds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker.pack (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packDefaultConds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.EventStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.EventStatus - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.EventStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel.getCommonQuestsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel.getCommonQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel.setCommonQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__setQuestNavigationStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onEventsUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__createModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress - **IMPORTS** -> gui.server_events.conditions (Runtime module namespace reference)