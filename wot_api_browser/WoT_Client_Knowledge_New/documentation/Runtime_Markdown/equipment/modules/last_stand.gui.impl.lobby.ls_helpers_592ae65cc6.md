# last_stand.gui.impl.lobby.ls_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.ls_helpers
- **Objects:** 350
- **Updated:** 2026-12-02 11:20:54

## Objects

### last_stand.gui.impl.lobby.ls_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "ArtefactStates", 
    "AsyncReturn", 
    "BOOSTER_FACTOR_NAMES", 
    "BOOSTER_FACTOR_OPERATIONS", 
    "BonusItemViewModel", 
    "EventInfoModel", 
    "ILSArtefactsController", 
    "ILSController", 
    "ILSQuestsUICache", 
    "INF_DISPLAY_BONUSES", 
    "LSBonusesAwardsComposer", 
    "MAX_SKILLS_EFFICIENCY", 
    "PROMINENT_REWARD_TOOLTIP_ID", 
    "RewardPathViewModel", 
    "UseHeaderNavigationImpossible", 
    "Vehicle", 
    "absolute_import", 
    "bonuses_formatters", 
    "dependency", 
    "fillBaseBonusProperties", 
    "fillProminentBonus", 
    "fillRewardPathWidgetViewModel", 
    "fillRewards", 
    "fillRewardsForTooltips", 
    "forwardAsFuture", 
    "getArtefactState", 
    "getBonusPriority", 
    "getBoosterFactorsParam", 
    "getImgName", 
    "getLSMetaAwardFormatter", 
    "getLSVehicleStatus", 
    "getNiceNumberFormat", 
    "getQuestDescription", 
    "getQuestFinishTimeLeft", 
    "isCustomizationHangarDisabled", 
    "isQuestCompleted", 
    "platoon_helpers", 
    "time_utils", 
    "typing", 
    "wg_async", 
    "wg_await", 
    "wraps"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getLabel", 
    "getName", 
    "getOverlayType", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getUserName", 
    "getValue", 
    "setIcon", 
    "setLabel", 
    "setName", 
    "setOverlayType", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setUserName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController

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

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.artefactsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.geArtefactIDFromOpenToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefactIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefactProgressPointsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefactsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getAvailableArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getCurrentArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getLackOfPointsForArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getLackOfPointsForArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getLastUnopenedArtefactId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getMainGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getMaxArtefactsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getProgressPointsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getRareAttachmentsFromArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isArtefactHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isArtefactOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isArtefactReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.openArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID, isSkipQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.regularArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.remainNotOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.resetSelectedArtefactID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.selectedArtefactID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController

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

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.ls_helpers.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.ls_helpers.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** User Interface, Entities and Components

### last_stand.gui.impl.lobby.ls_helpers.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_helpers.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.INF_DISPLAY_BONUSES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

999

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getDataAmount", 
    "getDataCollected", 
    "getIsCompleted", 
    "getTimeLeft", 
    "onClick", 
    "setCurrentProgress", 
    "setDataAmount", 
    "setDataCollected", 
    "setIsCompleted", 
    "setTimeLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getDataAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getDataCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setDataAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setDataCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Animation, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.fillRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.fillRewardsForTooltips

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_helpers.getBonusPriority

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.getImgName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.getQuestDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_helpers.getQuestFinishTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_helpers.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

## Relationships

- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getTooltipId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setTooltipContentId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setTooltipId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getTooltipContentId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setCurrentProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getIsCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setIsCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getDataCollected (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setDataAmount (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getCurrentProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setDataCollected (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getDataAmount (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeDescr (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoReturn (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasTurrets (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._calcSellPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.roleLabel (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.radio (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRentPromotion (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.lastCrew (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._getShortInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isGroupReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getExtraIconInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.roleActions (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.consumables (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentalIsActive (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.searchableShortUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.settings (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.gun (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.initCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRestoreAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAnchors (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__createModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.clanLock (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.optDevices (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.postProgression (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.installPostProgressionItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPostProgressionExists (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isWheeledTech (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.tags (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._buildCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.searchableUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSelected (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPostProgressionActive (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayRent (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getNewC11nItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasNationGroup (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.miscAttrs (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.setOutfits (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getOutfitComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPurchased (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoRepair (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.chassis (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoLoadFull (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeBigIconResource (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.bonuses (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._compare (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTelecomRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.buyPrices (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isStorageHidden (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.canSell (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.tradeOffPrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isWotPlus (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.checkUndamagedState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.turret (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInBattle (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getGUIEmblemID (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.lock (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCollectible (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.type (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.engine (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.rotationGroupIdx (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInUnit (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconContour (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getPerfectCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.battleBoosters (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.repairCost (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.canNotBeSold (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.setupLayouts (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getMechanics (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSeasonRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.discountPercentage (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEarnCrystals (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasConsumables (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAwaitingBattle (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._parserOptDevs (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.roleActionsLabels (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isReadyToFight (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isScout (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRoleSlotExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.restorePrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getSimilarCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFreeXpReserve (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasBonusCamo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeOfLockingArena (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.rotationGroupNum (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.longUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isXPToTman (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.setCustomState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoEquipFull (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoEmpty (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasStyle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasBattleTurrets (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.currentSeasonRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.clearCustomState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentLeftTime (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayPurchase (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFavorite (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconSmall (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasLockMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isObserver (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRecentlyRestored (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasRentPackages (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.unlockedBy (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.canTradeIn (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isExternalRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isBroken (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.maxRentDuration (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.crew (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRented (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoEquip (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSecret (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.ammoMinSize (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewHidden (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRestorePossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconUniqueLight (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.postProgressionAvailability (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.dailyXPFactor (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentCompensation (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getUnlocksDescr (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPremiumIGR (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.name (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTelecomDealOver (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.level (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.canTradeOff (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasOptionalDevices (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getRentPackage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPreviewAllowed (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoRentStyle (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPremium (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasLimitedRestore (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFreeExchange (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.groupIDs (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTelecom (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentExpiryTime (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentLeftBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isUnique (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTradeInAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasModulesToSelect (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.health (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.setCustomOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.invID (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentalIsOver (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.ammoMaxSize (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentLeftWins (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRentable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasShells (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._getDescriptor (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.createAppliedOutfits (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFullyElite (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.modules (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.outfits (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewWithSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabledForBuy (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconUnique (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.minRentDuration (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoFull (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getShopIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoLoad (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.xp (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasDisclaimer (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInPrebattle (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCustomStateSet (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.clearPostProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.shells (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabled (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayRestore (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRentAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewFull (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._mayPurchase (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAlive (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._parseCompDescr (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.compactDescr (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.battleAbilities (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isElite (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isUnrecoverable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOutfitLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.fuelTank (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.fullDescription (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentPackages (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.copyCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getDisclaimerTag (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.crewIndices (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._sortByType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasCrew (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEquipmentLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCustomState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.calcCrewBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.activeInNationGroup (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.modelState (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.role (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isModeHidden (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.minRentPrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRoleSlotActive (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.icon (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.userName (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.installPostProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.shortUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentExpiryState (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.getBonusCamo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRotationApplied (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSQuestsUICache - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.ILSQuestsUICache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getDateTimeString (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.EventInfoModel.getTimerMsg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getTillTimeString (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers - **IMPORTS** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer._packBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer._packMergedBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.UseHeaderNavigationImpossible - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.BOOSTER_FACTOR_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.ArtefactStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.ArtefactStates - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.ArtefactStates._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BOOSTER_FACTOR_OPERATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers - **IMPORTS** -> last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)