# gui.battle_pass.state_machine.state_machine_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_pass.state_machine.state_machine_helpers
- **Objects:** 159
- **Updated:** 2026-12-02 11:04:25

## Objects

### gui.battle_pass.state_machine.state_machine_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/state_machine/state_machine_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BATTLE_PASS_OFFER_TOKEN_PREFIX", 
    "BATTLE_PASS_TOKEN_3D_STYLE", 
    "BattlePassRewardReason", 
    "EventNotificationCommand", 
    "IBattlePassController", 
    "IOffersDataProvider", 
    "NotificationEvent", 
    "R", 
    "_getOfferByGiftToken", 
    "_isRewardChoiceToken", 
    "_logger", 
    "absolute_import", 
    "defaultEventMethod", 
    "dependency", 
    "getBattlePassPassEntitlementName", 
    "getBattlePassShopEntitlementName", 
    "getOfferTokenByGift", 
    "getStyleInfoForChapter", 
    "isPostProgressionChapter", 
    "isProgressionComplete", 
    "logging", 
    "makeChapterMediaName", 
    "multipleBattlePassPurchasedEventMethod", 
    "needToShowVideo", 
    "packStartEvent", 
    "packToken", 
    "processRewardsToChoose", 
    "range", 
    "separateRewards", 
    "showBattlePass", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.BATTLE_PASS_OFFER_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:battle_pass:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.BATTLE_PASS_TOKEN_3D_STYLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_pass:3D_style:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.BattlePassRewardReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE", 
    "DEFAULT", 
    "INVOICE", 
    "PURCHASE_BATTLE_PASS", 
    "PURCHASE_BATTLE_PASS_LEVELS", 
    "PURCHASE_BATTLE_PASS_MULTIPLE", 
    "PURCHASE_BATTLE_PASS_WITH_LEVELS", 
    "PURCHASE_REASONS", 
    "REASONS_WITH_STARTER_PACK", 
    "SELECT_CHAPTER", 
    "SELECT_REWARD", 
    "STYLE_UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_EventNotificationCommand__event", 
    "execute", 
    "fini", 
    "getEvent", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.getEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.NotificationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_args", 
    "_kwargs", 
    "_method", 
    "isEventSet"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.battle_pass.state_machine.state_machine_helpers.NotificationEvent.isEventSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.NotificationEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.battle_pass.state_machine.state_machine_helpers.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.state_machine_helpers._getOfferByGiftToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers._isRewardChoiceToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_pass.state_machine.state_machine_helpers.defaultEventMethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.getBattlePassPassEntitlementName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.getBattlePassShopEntitlementName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.getOfferTokenByGift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.getStyleInfoForChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.isPostProgressionChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.isProgressionComplete

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.makeChapterMediaName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.multipleBattlePassPurchasedEventMethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.battle_pass.state_machine.state_machine_helpers.needToShowVideo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.packStartEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.packToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.processRewardsToChoose

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.range"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.range"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.range"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.range"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.range"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.range"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.state_machine_helpers.separateRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.state_machine_helpers.showBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.stop (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.update (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.fini (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.init (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.start (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.NotificationEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.state_machine_helpers.NotificationEvent - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.NotificationEvent.isEventSet (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.execute (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.init (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.getEvent (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.fini (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.getWindow (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_pass.state_machine.state_machine_helpers.BattlePassRewardReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.state_machine_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.state_machine.state_machine_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.state_machine.state_machine_helpers.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.battle_pass.state_machine.state_machine_helpers.range - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.range.count (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.range - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.range.index (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.range - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.state_machine_helpers.range.stop (Runtime property descriptor)
- gui.battle_pass.state_machine.state_machine_helpers.range - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.state_machine_helpers.range.start (Runtime property descriptor)
- gui.battle_pass.state_machine.state_machine_helpers.range - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.state_machine_helpers.range.step (Runtime property descriptor)
- gui.battle_pass.state_machine.state_machine_helpers.range - **DECLARES_METHOD** -> gui.battle_pass.state_machine.state_machine_helpers.range._newrange__getitem_slice (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers - **IMPORTS** -> typing (Runtime module namespace reference)