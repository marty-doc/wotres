# last_stand.gui.impl.lobby.reward_path_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.reward_path_view
- **Objects:** 193
- **Updated:** 2026-12-02 11:20:59

## Objects

### last_stand.gui.impl.lobby.reward_path_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "AdditionalDataTooltipView", 
    "BackportTooltipWindow", 
    "BoosterTooltipView", 
    "BundleCard", 
    "IDifficultyLevelController", 
    "ILSArtefactsController", 
    "ILSController", 
    "PointsTooltipView", 
    "QuestsCardPresenter", 
    "R", 
    "REWARD_PATH_ENTER", 
    "REWARD_PATH_EXIT", 
    "RewardPathArtefactViewModel", 
    "RewardPathView", 
    "RewardPathViewModel", 
    "RewardPathWindow", 
    "SequenceIDGenerator", 
    "SwitcherPresenter", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "_R_BACKPORT_TOOLTIP", 
    "absolute_import", 
    "createTooltipData", 
    "dependency", 
    "events", 
    "fillRewards", 
    "g_eventBus", 
    "getLobbyStateMachine", 
    "playSound", 
    "showMetaIntroView", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.AdditionalDataTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.BackportTooltipWindow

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

### last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "eventsCache", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.BundleCard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BundleCard__fillModel", 
    "_BundleCard__onBundlesUpdated", 
    "_BundleCard__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "lsShopCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy, Store and Purchases

### last_stand.gui.impl.lobby.reward_path_view.BundleCard._BundleCard__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BundleCard"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.BundleCard._BundleCard__onBundlesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BundleCard"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy, Store and Purchases

### last_stand.gui.impl.lobby.reward_path_view.BundleCard._BundleCard__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BundleCard"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy, Store and Purchases

### last_stand.gui.impl.lobby.reward_path_view.BundleCard._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BundleCard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.BundleCard._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BundleCard"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy, Store and Purchases

### last_stand.gui.impl.lobby.reward_path_view.BundleCard.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BundleCard"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "artefactsSorted", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "onArtefactSettingsUpdated", 
    "onArtefactStatusUpdated", 
    "onProgressPointsUpdated", 
    "openArtefact", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.artefactsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.geArtefactIDFromOpenToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefactIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefactProgressPointsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefactsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getAvailableArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getCurrentArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getLackOfPointsForArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getLackOfPointsForArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getLastUnopenedArtefactId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getMainGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getMaxArtefactsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getProgressPointsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getRareAttachmentsFromArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isArtefactHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isArtefactOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isArtefactReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.openArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID, isSkipQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.regularArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.remainNotOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.resetSelectedArtefactID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.selectedArtefactID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, File System and Packages

### last_stand.gui.impl.lobby.reward_path_view.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, File System and Packages

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, File System and Packages

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Hangar and Garage

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Hangar and Garage

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, File System and Packages

### last_stand.gui.impl.lobby.reward_path_view.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Hangar and Garage

### last_stand.gui.impl.lobby.reward_path_view.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, File System and Packages

### last_stand.gui.impl.lobby.reward_path_view.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, File System and Packages

### last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_PointsTooltipView__ctx", 
    "_PointsTooltipView__isPostBattle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "lsShopCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_MAX_BONUSES_IN_VIEW", 
    "_QuestsCardPresenter__eventsCache", 
    "_QuestsCardPresenter__fillViewModel", 
    "_QuestsCardPresenter__getActiveQuest", 
    "_QuestsCardPresenter__getFirstBonusConditionCumulativeProgress", 
    "_QuestsCardPresenter__getFirstConditionIcon", 
    "_QuestsCardPresenter__getTimeToStatusChange", 
    "_QuestsCardPresenter__initQuest", 
    "_QuestsCardPresenter__isDailyQuest", 
    "_QuestsCardPresenter__lsCtrl", 
    "_QuestsCardPresenter__onClick", 
    "_QuestsCardPresenter__onMarkAsViewed", 
    "_QuestsCardPresenter__onNotifyStatusChange", 
    "_QuestsCardPresenter__onSyncQuestCompleted", 
    "_QuestsCardPresenter__onTokensUpdated", 
    "_QuestsCardPresenter__questsCache", 
    "_QuestsCardPresenter__setWidgetState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getFirstConditionKeyName", 
    "_init", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Missions and Objectives

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getActiveQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getFirstBonusConditionCumulativeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getFirstConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, questConditions, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getTimeToStatusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__initQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__isDailyQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onNotifyStatusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Missions and Objectives

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onSyncQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, File System and Packages, Missions and Objectives

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__setWidgetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, File System and Packages

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Missions and Objectives

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._getFirstConditionKeyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questConditions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.REWARD_PATH_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_reward_path_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.REWARD_PATH_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_reward_path_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getCost", 
    "getId", 
    "getIndex", 
    "getIsCompleted", 
    "getRewards", 
    "getRewardsType", 
    "setCost", 
    "setId", 
    "setIndex", 
    "setIsCompleted", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_MAX_BONUSES_IN_VIEW", 
    "_RewardPathView__fillArtefacts", 
    "_RewardPathView__fillItems", 
    "_RewardPathView__onArtefactStatusUpdated", 
    "_RewardPathView__onClose", 
    "_RewardPathView__onPointsUpdated", 
    "_RewardPathView__onViewLoaded", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getEvents", 
    "_initialize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "difficultyCtrl", 
    "lsArtefactsCtrl", 
    "lsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__fillArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__fillItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onArtefactStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getArtefacts", 
    "getArtefactsType", 
    "getCurrentArtefactID", 
    "getOpenFromQuestCard", 
    "getPoints", 
    "goToMission", 
    "onAbout", 
    "onClose", 
    "onShowIntro", 
    "onViewLoaded", 
    "setArtefacts", 
    "setCurrentArtefactID", 
    "setOpenFromQuestCard", 
    "setPoints"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getArtefactsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getCurrentArtefactID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getOpenFromQuestCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Missions and Objectives

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setCurrentArtefactID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setOpenFromQuestCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Missions and Objectives

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.RewardPathWindow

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

### last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onClose", 
    "_onEventDisabled", 
    "_onLoading", 
    "lsCtrl", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._onEventDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, File System and Packages

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent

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

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl"
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl"
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl"
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl"
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl"
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl"
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl"
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl"
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl"
}

### last_stand.gui.impl.lobby.reward_path_view._R_BACKPORT_TOOLTIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.fillRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.reward_path_view.showMetaIntroView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

## Relationships

- last_stand.gui.impl.lobby.reward_path_view.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getArtefactsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getOpenFromQuestCard (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setOpenFromQuestCard (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getCurrentArtefactID (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setCurrentArtefactID (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.max (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.next (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._init (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getTimeToStatusChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__initQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__setWidgetState (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onSyncQuestCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getFirstConditionIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onTokensUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onNotifyStatusChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__isDailyQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._getFirstConditionKeyName (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getFirstBonusConditionCumulativeProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getActiveQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onMarkAsViewed (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onArtefactStatusUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__fillArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__fillItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onPointsUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onViewLoaded (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathView._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.BundleCard._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.BundleCard._BundleCard__onBundlesUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.reward_path_view.BundleCard.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.BundleCard._BundleCard__fillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.BundleCard._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.BundleCard._BundleCard__onClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onClosed (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onMinimize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.WindowImpl.center (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.reward_path_view.WindowImpl.area (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.WindowImpl.move (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.WindowImpl.cascade (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.reward_path_view.WindowImpl.windowModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.AdditionalDataTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._onEventDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getIsCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setIsCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getId (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setId (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getRewardsType (Runtime class dictionary)