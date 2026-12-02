# gui.collection.collections_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.collection.collections_helpers
- **Objects:** 210
- **Updated:** 2026-12-02 11:04:52

## Objects

### gui.collection.collections_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/collection/collections_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "COLLECTION_ITEM_RES_KEY_TEMPLATE", 
    "COLLECTION_RES_PREFIX", 
    "GUI_ITEM_TYPE", 
    "IBattlePassController", 
    "ICollectionsSystemController", 
    "IItemsCache", 
    "ItemType", 
    "R", 
    "REQ_CRITERIA", 
    "SoundGroups", 
    "Sounds", 
    "UNUSABLE_COLLECTION_ENTITIES", 
    "USABLE_COLLECTION_ENTITIES", 
    "backport", 
    "composeBonuses", 
    "dependency", 
    "findFirst", 
    "first", 
    "g_currentVehicle", 
    "getCollectionRes", 
    "getCustomizationName", 
    "getCustomizationPreviewType", 
    "getDossierName", 
    "getImagePath", 
    "getItemInfo", 
    "getItemName", 
    "getItemPreviewType", 
    "getItemResKey", 
    "getNationConfig", 
    "getNationGroups", 
    "getNonQuestBonuses", 
    "getSingleVehicleForCustomization", 
    "getTankmanFullName", 
    "getUnusableItemName", 
    "getUsableItemName", 
    "getVehicleForCollectionStyle", 
    "getVehicleForStyleItem", 
    "loadBattlePassFromCollections", 
    "loadCollectionsFromBattlePass", 
    "loadHangarFromCollections", 
    "mergeBonuses", 
    "nations", 
    "replace_none_kwargs", 
    "setHangarState", 
    "showBattlePass", 
    "showCollectionStylePreview", 
    "showCollectionWindow", 
    "showHangar", 
    "showStylePreview", 
    "showStyleProgressionPreview", 
    "splitBonuses", 
    "switchHangarFilteredFilter", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.COLLECTION_ITEM_RES_KEY_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{}_{}_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.COLLECTION_RES_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collection_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.IBattlePassController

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.collection.collections_helpers.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### gui.collection.collections_helpers.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.collection.collections_helpers.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.collection.collections_helpers.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.collection.collections_helpers.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.collection.collections_helpers.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.collection.collections_helpers.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.collection.collections_helpers.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.collection.collections_helpers.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.collection.collections_helpers.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.collection.collections_helpers.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### gui.collection.collections_helpers.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### gui.collection.collections_helpers.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.collection.collections_helpers.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.collection.collections_helpers.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.collection.collections_helpers.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.collection.collections_helpers.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.collection.collections_helpers.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.collection.collections_helpers.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.collection.collections_helpers.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.collection.collections_helpers.ICollectionsSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.collection.collections_helpers.ICollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.collection.collections_helpers.IItemsCache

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

**Additional Topics:** User Interface

### gui.collection.collections_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.collections_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.collection.collections_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.collections_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.collections_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.collection.collections_helpers.ItemType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "MEDAL", 
    "NOTE", 
    "OTHERCUSTOMIZATION", 
    "PHOTO", 
    "STYLE2D", 
    "STYLE3D", 
    "TANKMAN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.ItemType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.ItemType"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.collection.collections_helpers.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.collection.collections_helpers.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.collection.collections_helpers.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.collection.collections_helpers.Sounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "REWARD_SCREEN", 
    "STATE_PLACE", 
    "STATE_PLACE_GARAGE", 
    "STATE_PLACE_TASKS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Sound and Audio, User Interface

### gui.collection.collections_helpers.Sounds._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.collections_helpers.Sounds"
}

**Additional Topics:** Sound and Audio, User Interface

### gui.collection.collections_helpers.composeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.collection.collections_helpers.getCollectionRes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.getCustomizationName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.collection.collections_helpers.getCustomizationPreviewType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage

### gui.collection.collections_helpers.getDossierName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.getImagePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imageResource)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface

### gui.collection.collections_helpers.getItemInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.getItemName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.getItemPreviewType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.getItemResKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.getNationConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.collection.collections_helpers.getNationGroups

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, isPremium)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.collection.collections_helpers.getSingleVehicleForCustomization

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customization)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.collection.collections_helpers.getTankmanFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.collection.collections_helpers.getUnusableItemName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.getUsableItemName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.getVehicleForCollectionStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.collection.collections_helpers.getVehicleForStyleItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.collection.collections_helpers.loadBattlePassFromCollections

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (presenterID=, chapterID=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.collection.collections_helpers.loadCollectionsFromBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.collection.collections_helpers.loadHangarFromCollections

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.collection.collections_helpers.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.setHangarState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.collection.collections_helpers.showBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.collection.collections_helpers.showCollectionStylePreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization

### gui.collection.collections_helpers.showCollectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.collection.collections_helpers.showStylePreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization

### gui.collection.collections_helpers.showStyleProgressionPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, style, descr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Progression and Economy

### gui.collection.collections_helpers.splitBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.collection.collections_helpers.switchHangarFilteredFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (on=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- gui.collection.collections_helpers.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isPaused (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getState (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isActive (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isBought (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.isVisible (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.collection.collections_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.collection.collections_helpers.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.collection.collections_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.collection.collections_helpers.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_PROPERTY** -> gui.collection.collections_helpers.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.collection.collections_helpers.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.collections_helpers.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.collection.collections_helpers - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.collection.collections_helpers.ItemType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.collection.collections_helpers.ItemType - **DECLARES_METHOD** -> gui.collection.collections_helpers.ItemType._member_type_ (Runtime class dictionary)
- gui.collection.collections_helpers.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.collections_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.collection.collections_helpers.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.collection.collections_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.collection.collections_helpers.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.collection.collections_helpers - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.collection.collections_helpers - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.collection.collections_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.collection.collections_helpers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.collection.collections_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.collection.collections_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.collection.collections_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.collection.collections_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.collection.collections_helpers.IItemsCache.items (Runtime property descriptor)
- gui.collection.collections_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.collection.collections_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.collection.collections_helpers.IItemsCache - **DECLARES_METHOD** -> gui.collection.collections_helpers.IItemsCache.update (Runtime class dictionary)
- gui.collection.collections_helpers.IItemsCache - **DECLARES_METHOD** -> gui.collection.collections_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.collection.collections_helpers.IItemsCache - **DECLARES_METHOD** -> gui.collection.collections_helpers.IItemsCache.init (Runtime class dictionary)
- gui.collection.collections_helpers.IItemsCache - **DECLARES_METHOD** -> gui.collection.collections_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.collection.collections_helpers.Sounds - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.collection.collections_helpers.Sounds - **DECLARES_METHOD** -> gui.collection.collections_helpers.Sounds._member_type_ (Runtime class dictionary)