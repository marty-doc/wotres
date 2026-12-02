# comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress
- **Objects:** 95
- **Updated:** 2026-12-02 10:58:41

## Objects

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "BattleQuestUIDataPacker", 
    "CommonBattleQuestProgressModel", 
    "CommonBattleQuestsProgressModel", 
    "Comp7LightProgressionQuestsPresenter", 
    "EventStatus", 
    "ExtendedTextTooltip", 
    "IProgressionCategoryPresenter", 
    "MAX_BONUS_LIMIT", 
    "R", 
    "TokenUIDataPacker", 
    "ViewComponent", 
    "absolute_import", 
    "args2params", 
    "conditions", 
    "constants", 
    "getBattleResults", 
    "getComp7LightBonusPacker", 
    "getReceivedTokensInfo", 
    "packBonusesWithActualTokensConvertion", 
    "showComp7LightProgressionView"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip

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

**Additional Topics:** Missions and Objectives, Progression and Economy, Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Battle Logic, Battle Modes and Scenarios

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BackportTooltipWindow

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

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker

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

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packBonusConds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packDefaultConds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packPostBattleConds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel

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

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getCurrentCompletionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getDefaultMaxCompletionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getGuiDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getMaxCompletionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getNavigationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setCurrentCompletionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setDefaultMaxCompletionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setGuiDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setMaxCompletionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setNavigationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel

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

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel.getCommonQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel.getCommonQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel.setCommonQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_Comp7LightProgressionQuestsPresenter__createModel", 
    "_Comp7LightProgressionQuestsPresenter__getTooltipData", 
    "_Comp7LightProgressionQuestsPresenter__onNavigate", 
    "_PLUGIN_PATH", 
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

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, pCur, pPrev, isCompleted, questTokensConvertion, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, File System and Packages

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.EventStatus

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

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.EventStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.EventStatus"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip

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

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter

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

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, File System and Packages

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.MAX_BONUS_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.R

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

**Additional Topics:** Missions and Objectives, XML and Game Configuration, Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.TokenUIDataPacker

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

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.TokenUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.TokenUIDataPacker"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent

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

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.getBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.getComp7LightBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.getReceivedTokensInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.packBonusesWithActualTokensConvertion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pCur, model, event, questTokensConvertion, questTokensCount, tooltipData, bonusPacker)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.showComp7LightProgressionView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

## Relationships

- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.TokenUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.TokenUIDataPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.TokenUIDataPacker.pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.quest_model.QuestModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getDefaultMaxCompletionCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getNavigationEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setDefaultMaxCompletionCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setHidden (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setGuiDisabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getHidden (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setMaxCompletionCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getGuiDisabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getMaxCompletionCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setNavigationEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setCurrentCompletionCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getCurrentCompletionCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.getViewAlias (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__onNavigate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._updateProgress (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.getPathToResource (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__createModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__getTooltipData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.EventStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.EventStatus - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.EventStatus._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel.getCommonQuestsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel.getCommonQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel.setCommonQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.setEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._initChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._prepareChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.dependencies (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._setChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._registerChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._constructChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._removeChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._getRoot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.dependents (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._getChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress - **IMPORTS** -> constants (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._getBonusPacker (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker.getTooltipData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packPostBattleConds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packBonusConds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker.pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packDefaultConds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress - **IMPORTS** -> gui.server_events.conditions (Runtime module namespace reference)