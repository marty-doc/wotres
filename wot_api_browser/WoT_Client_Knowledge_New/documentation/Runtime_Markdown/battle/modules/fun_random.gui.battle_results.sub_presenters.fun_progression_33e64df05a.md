# fun_random.gui.battle_results.sub_presenters.fun_progression

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.gui.battle_results.sub_presenters.fun_progression
- **Objects:** 93
- **Updated:** 2026-12-02 10:59:22

## Objects

### fun_random.gui.battle_results.sub_presenters.fun_progression

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_progression.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BattleResultsSubPresenter", 
    "FunAssetPacksMixin", 
    "FunPbsProgressionHelper", 
    "FunPbsUnlimitedProgressionHelper", 
    "FunProgressionSubPresenter", 
    "FunProgressionWatcher", 
    "FunRandomProgressModel", 
    "R", 
    "_RewardsData", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "fillIntsArray", 
    "isFunProgressionUnlimitedTrigger", 
    "namedtuple", 
    "packBonuses", 
    "packStageRewards", 
    "sortFunProgressionBonuses", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip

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

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ALT_TRIGGER_QUEST_ID", 
    "_COUNTER_ID", 
    "_EXECUTOR_QUEST_ID", 
    "_FunPbsProgressionHelper__getActiveQuests", 
    "_TRIGGER_QUEST_ID", 
    "_collectProgressionData", 
    "_getBonuses"
  ], 
  "bases": [
    "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper._FunPbsProgressionHelper__getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper._collectProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper._getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ALT_TRIGGER_QUEST_ID", 
    "_COUNTER_ID", 
    "_EXECUTOR_QUEST_ID", 
    "_TRIGGER_QUEST_ID", 
    "_collectProgressionData", 
    "_getBonuses"
  ], 
  "bases": [
    "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper._collectProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper._getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_FunProgressionSubPresenter__createProgressionHelper", 
    "_FunProgressionSubPresenter__packModel", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getTooltipData", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter._FunProgressionSubPresenter__createProgressionHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter._FunProgressionSubPresenter__packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, progressionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "getAssetsPointer", 
    "getCurrentPoints", 
    "getCurrentStage", 
    "getDescription", 
    "getEarnedPoints", 
    "getHasProgress", 
    "getIsInUnlimitedProgression", 
    "getMaximumPoints", 
    "getMaximumStage", 
    "getPreviousPoints", 
    "getPreviousStage", 
    "getRewards", 
    "getRewardsType", 
    "getStageRequiredCounters", 
    "getStageRequiredCountersType", 
    "setAssetsPointer", 
    "setCurrentPoints", 
    "setCurrentStage", 
    "setDescription", 
    "setEarnedPoints", 
    "setHasProgress", 
    "setIsInUnlimitedProgression", 
    "setMaximumPoints", 
    "setMaximumStage", 
    "setPreviousPoints", 
    "setPreviousStage", 
    "setRewards", 
    "setStageRequiredCounters"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getCurrentStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getEarnedPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getHasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getIsInUnlimitedProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getMaximumPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getMaximumStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getPreviousPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getPreviousStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getStageRequiredCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getStageRequiredCountersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setCurrentStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setEarnedPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setHasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setIsInUnlimitedProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setMaximumPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setMaximumStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setPreviousPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setPreviousStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setStageRequiredCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_RewardsData(tooltips, bonuses)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonuses", 
    "tooltips"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _RewardsData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _RewardsData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData.tooltips

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Python API and Object Model

### fun_random.gui.battle_results.sub_presenters.fun_progression.fillIntsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (numbers, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.isFunProgressionUnlimitedTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.packBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses, showCount, isSpecial)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.packStageRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_progression.sortFunProgressionBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.sub_presenters.fun_progression.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

## Relationships

- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper - **INHERITS** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper._collectProgressionData (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper._getBonuses (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setIsInUnlimitedProgression (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setHasProgress (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getDescription (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getPreviousStage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setRewards (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setEarnedPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getStageRequiredCountersType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getEarnedPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getPreviousPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setDescription (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getCurrentPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getMaximumPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setCurrentPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getStageRequiredCounters (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setPreviousStage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getRewardsType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setCurrentStage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setMaximumPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getMaximumStage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getIsInUnlimitedProgression (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getRewards (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getHasProgress (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setMaximumStage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setStageRequiredCounters (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setPreviousPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getCurrentStage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper - **INHERITS** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper._collectProgressionData (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper._FunPbsProgressionHelper__getActiveQuests (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper._getBonuses (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData.tooltips (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData._make (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData._replace (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData.bonuses (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData._asdict (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.finalize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.createToolTip (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.getTooltipData (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter._FunProgressionSubPresenter__packModel (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.packBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter._FunProgressionSubPresenter__createProgressionHelper (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.getViewModelType (Runtime class dictionary)