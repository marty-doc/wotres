# gui.impl.lobby.battle_pass.chapter_choice_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_pass.chapter_choice_view
- **Objects:** 285
- **Updated:** 2026-12-02 11:10:40

## Objects

### gui.impl.lobby.battle_pass.chapter_choice_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_pass/chapter_choice_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "Array", 
    "BattlePassAwardsManager", 
    "BattlePassConsts", 
    "ChapterChoicePresenter", 
    "ChapterChoiceViewModel", 
    "ChapterModel", 
    "ChapterState", 
    "ChapterStates", 
    "FinalReward", 
    "FinalRewardTypes", 
    "IBattlePassController", 
    "IItemsCache", 
    "MIN_LEVEL", 
    "NON_CHAPTER_ID", 
    "R", 
    "VIEW_ALIAS", 
    "ViewComponent", 
    "_CHAPTER_STATES", 
    "_FULL_PROGRESS", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "dependency", 
    "division", 
    "fillVehicleInfo", 
    "findFirst", 
    "getAllFinalRewards", 
    "getAttachmentsSetInfoForChapter", 
    "getDataByTankman", 
    "getFinalTankmen", 
    "getInfoPageURL", 
    "getStyleForChapter", 
    "getTimeExpirations", 
    "getVehicleByIntCD", 
    "getVehicleCDForStyle", 
    "getVehicleInfoForChapter", 
    "isPostProgressionChapter", 
    "logging", 
    "replaceNoneKwargsModel", 
    "showBattlePass", 
    "showBattlePassHowToEarnPointsView", 
    "showBattlePassTankmenVoiceover", 
    "showBrowserOverlayView", 
    "showFinalRewardPreviewBattlePassState", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.addArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.addBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.addMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.addNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.addReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.addString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.addViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.removeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.Array.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassAwardsManager__bonusesLayoutController", 
    "composeBonuses", 
    "getBigIcon", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "uniteTokenBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager.composeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager.hideInvisible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager.sortBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager.uniteTokenBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FAKE_QUEST_ID", 
    "FREE_MASK", 
    "MINIMAL_CHAPTER_NUMBER", 
    "PAID_MASK", 
    "RARE_REWARD_TAG", 
    "REWARD_BOTH", 
    "REWARD_FREE", 
    "REWARD_PAID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_ChapterChoicePresenter__battlePass", 
    "_ChapterChoicePresenter__checkBPState", 
    "_ChapterChoicePresenter__chooseMainChapter", 
    "_ChapterChoicePresenter__fillChapterFinalReward", 
    "_ChapterChoicePresenter__fillFinalAttachmentsSet", 
    "_ChapterChoicePresenter__fillFinalStyle", 
    "_ChapterChoicePresenter__fillFinalTankmen", 
    "_ChapterChoicePresenter__fillFinalVehicle", 
    "_ChapterChoicePresenter__fillFinalVehicleStyle", 
    "_ChapterChoicePresenter__fillProgression", 
    "_ChapterChoicePresenter__fillVehicle", 
    "_ChapterChoicePresenter__getChapterRewardType", 
    "_ChapterChoicePresenter__getChapterRewardsCount", 
    "_ChapterChoicePresenter__itemsCache", 
    "_ChapterChoicePresenter__onPointsUpdated", 
    "_ChapterChoicePresenter__selectChapter", 
    "_ChapterChoicePresenter__setExpirations", 
    "_ChapterChoicePresenter__showAboutView", 
    "_ChapterChoicePresenter__showPointsInfoView", 
    "_ChapterChoicePresenter__showPreview", 
    "_ChapterChoicePresenter__showTankmen", 
    "_ChapterChoicePresenter__updateBoughtChapters", 
    "_ChapterChoicePresenter__updateChapters", 
    "_ChapterChoicePresenter__updateChaptersProgression", 
    "_ChapterChoicePresenter__updateFreePoints", 
    "_ChapterChoicePresenter__updateSelectedChapter", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getEvents", 
    "_onLoading", 
    "activate", 
    "deactivate", 
    "onExtraChapterExpired", 
    "updateInitialData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__checkBPState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__chooseMainChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillChapterFinalReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalAttachmentsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalVehicleStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__getChapterRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__getChapterRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__selectChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__setExpirations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__showAboutView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__showPointsInfoView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__showPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__showTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__updateBoughtChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__updateChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__updateChaptersProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__updateFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__updateSelectedChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter.onExtraChapterExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter.updateInitialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "getChapters", 
    "getChaptersType", 
    "getFreePoints", 
    "getIsPostProgressionUnlocked", 
    "getSeasonNum", 
    "getSelectedChapter", 
    "onAboutClick", 
    "onBuyClick", 
    "onChapterSelect", 
    "onClose", 
    "onPointsInfoClick", 
    "onPreviewClick", 
    "onShowPostProgression", 
    "onViewLoaded", 
    "setChapters", 
    "setFreePoints", 
    "setIsPostProgressionUnlocked", 
    "setSeasonNum", 
    "setSelectedChapter", 
    "showTankmen"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.getChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.getChaptersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.getIsPostProgressionUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.getSelectedChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.setChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.setFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.setIsPostProgressionUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.setSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.setSelectedChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_initialize", 
    "getAttachmentsSetName", 
    "getChapterID", 
    "getChapterRewardsCount", 
    "getChapterState", 
    "getCurrentLevel", 
    "getCyclesCompletedCount", 
    "getExpireTime", 
    "getFinalRewardType", 
    "getIsBought", 
    "getIsExtra", 
    "getIsPostProgression", 
    "getIsVehicleInHangar", 
    "getLevelProgression", 
    "getMaxLevel", 
    "getStyleName", 
    "getTankmanNames", 
    "getTankmanNamesType", 
    "getTankmenScreenID", 
    "getTimeLeft", 
    "getVehicleInfoType", 
    "setAttachmentsSetName", 
    "setChapterID", 
    "setChapterRewardsCount", 
    "setChapterState", 
    "setCurrentLevel", 
    "setCyclesCompletedCount", 
    "setExpireTime", 
    "setFinalRewardType", 
    "setIsBought", 
    "setIsExtra", 
    "setIsPostProgression", 
    "setIsVehicleInHangar", 
    "setLevelProgression", 
    "setMaxLevel", 
    "setStyleName", 
    "setTankmanNames", 
    "setTankmenScreenID", 
    "setTimeLeft", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getAttachmentsSetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getChapterRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getCyclesCompletedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getFinalRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getIsBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getIsExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getIsPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getIsVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getStyleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getTankmanNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getTankmanNamesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getVehicleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setAttachmentsSetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setChapterRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setCyclesCompletedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setFinalRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setIsBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setIsExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setIsPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setIsVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setStyleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setTankmanNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.vehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOT_STARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOTSTARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ChapterStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ChapterStates"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.FinalReward

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ATTACHMENTS_SET", 
    "BATTLE_QUEST", 
    "PROGRESSIVE_STYLE", 
    "STYLE", 
    "TANKMAN", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.FinalReward._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.FinalReward"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.FinalRewardTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ATTACHMENTSSET", 
    "POSTPROGRESSION", 
    "STYLE", 
    "TANKMAN", 
    "VEHICLE", 
    "VEHICLESTYLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.FinalRewardTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.FinalRewardTypes"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.MIN_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.NON_CHAPTER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.chapter_choice_view.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent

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

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.chapter_choice_view._FULL_PROGRESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.battle_pass.chapter_choice_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.fillVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.getAllFinalRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.getAttachmentsSetInfoForChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.getDataByTankman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankman)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.getFinalTankmen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.getInfoPageURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.getStyleForChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.getTimeExpirations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.getVehicleByIntCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.getVehicleCDForStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.getVehicleInfoForChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.isPostProgressionChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.chapter_choice_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.showBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.showBattlePassHowToEarnPointsView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.showBattlePassTankmenVoiceover

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.chapter_choice_view.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.chapter_choice_view.showFinalRewardPreviewBattlePassState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__showPreview (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__updateSelectedChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillChapterFinalReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__showAboutView (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__showTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__setExpirations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__selectChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__getChapterRewardType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__showPointsInfoView (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__getChapterRewardsCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__updateBoughtChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalVehicleStyle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._fillModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalStyle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter.onExtraChapterExpired (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__chooseMainChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__updateChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalAttachmentsSet (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__checkBPState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__updateChaptersProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__updateFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoicePresenter._ChapterChoicePresenter__fillProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setIsExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setIsBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getChapterRewardsCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setIsVehicleInHangar (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setChapterRewardsCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getAttachmentsSetName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getMaxLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setIsPostProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getFinalRewardType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getIsBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getIsPostProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setTankmanNames (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setStyleName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getExpireTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setAttachmentsSetName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setFinalRewardType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getCyclesCompletedCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getIsVehicleInHangar (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getTankmanNamesType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getTankmanNames (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setMaxLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getStyleName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getIsExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setCyclesCompletedCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.setExpireTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.getChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.battle_pass.chapter_choice_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.FinalReward - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.FinalReward - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.FinalReward - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.FinalReward._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager.uniteTokenBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager.getBigIcon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager.sortBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager.hideInvisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.BattlePassAwardsManager.composeBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.FinalRewardTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.FinalRewardTypes - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.FinalRewardTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.getChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.getSelectedChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.getChaptersType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.setSelectedChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.setChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.setSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.setIsPostProgressionUnlocked (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.getIsPostProgressionUnlocked (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel.setFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterChoiceViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.ChapterStates - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.ChapterStates._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.setString (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.addString (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.remove (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array._gorg (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.chapter_choice_view.Array.reserve (Runtime class dictionary)
- gui.impl.lobby.battle_pass.chapter_choice_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)