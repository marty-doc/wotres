# gui.limited_ui.lui_tokens_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.limited_ui.lui_tokens_storage
- **Objects:** 350
- **Updated:** 2026-12-02 11:14:24

## Objects

### gui.limited_ui.lui_tokens_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/limited_ui/lui_tokens_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "BATTLE_MODE_VEHICLE_TAGS", 
    "CACHE_SYNC_REASON", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IAchievementsController", 
    "IBattleMattersController", 
    "IBattlePassController", 
    "IEventsCache", 
    "IGoodiesCache", 
    "IItemsCache", 
    "LimitedUICondition", 
    "LimitedUITokenInfo", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "PM_BRANCH", 
    "REQ_CRITERIA", 
    "_AdvancedAchievementsCount", 
    "_BattleCountCondition", 
    "_BattleMattersCompletedQuests", 
    "_BattlePassPoints", 
    "_BluePrintsAvailability", 
    "_DailyMissionsCompletedCount", 
    "_MinNonPremiumVehicleLevel", 
    "_MinUnlockedVehicleLevel", 
    "_MinVehicleLevel", 
    "_PermanentFalse", 
    "_PermanentTrue", 
    "_PersonalMissionsActive", 
    "_PersonalReservesAvailability", 
    "_REGISTER_TOKENS", 
    "_VEHICLE_LEVEL_TOKENS", 
    "_VehicleCondition", 
    "_VehicleInventoryCondition", 
    "_VehicleInventoryUpdater", 
    "_WereRealMoneyExpenses", 
    "chain", 
    "collectLimitedUITokens", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "getTokensInfo", 
    "getTypeOfCompactDescr", 
    "itervalues", 
    "namedtuple", 
    "registerLimitedUITokens", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.limited_ui.lui_tokens_storage.IAchievementsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "getAchievementByID", 
    "getCurrentScore", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getProgress", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getTotalAchievementsCount", 
    "getTotalScore", 
    "getTotalUnseenAdvancedAchievementsCount", 
    "getTrophiesAchievements", 
    "getTrophiesAchievementsScore", 
    "getUnseenAdvancedAchievements", 
    "getUnseenAdvancedAchievementsCount", 
    "getUnseenTrophiesAdvancedAchievementsCount", 
    "initUnseenAdvancedAchievements", 
    "onNewAchievementsEarned", 
    "onUnseenAchievementsUpdate", 
    "onUpdate", 
    "seeUnseenAdvancedAchievement", 
    "seeUnseenTrophiesAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getCurrentScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getTrophiesAchievements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getTrophiesAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getUnseenAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.initUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.seeUnseenAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IAchievementsController.setShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattleMattersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.limited_ui.lui_tokens_storage.IBattlePassController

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

### gui.limited_ui.lui_tokens_storage.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.limited_ui.lui_tokens_storage.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.limited_ui.lui_tokens_storage.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_tokens_storage.LimitedUICondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_LimitedUICondition__isActive", 
    "_LimitedUICondition__subscribe", 
    "_LimitedUICondition__tokenID", 
    "_LimitedUICondition__unsubscribe", 
    "_LimitedUICondition__value", 
    "_clear", 
    "_getCallbacks", 
    "_getEvents", 
    "_getValue", 
    "_update", 
    "activate", 
    "deactivate", 
    "finalize", 
    "initialize", 
    "onConditionValueUpdated", 
    "tokenID", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._LimitedUICondition__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._LimitedUICondition__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition.tokenID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUICondition.value

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

LimitedUITokenInfo(tokenID, clazz, args)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "clazz", 
    "tokenID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new LimitedUITokenInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new LimitedUITokenInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo.clazz

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo.tokenID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA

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

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._BattleCountCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleCountCondition__itemsCache", 
    "_BattleCountCondition__onSyncCompleted", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.limited_ui.lui_tokens_storage._BattleCountCondition._BattleCountCondition__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattleCountCondition"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface

### gui.limited_ui.lui_tokens_storage._BattleCountCondition._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattleCountCondition"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage._BattleCountCondition._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattleCountCondition"
}

**Additional Topics:** Battle Logic, User Interface

### gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleMattersCompletedQuests__battleMattersController", 
    "_BattleMattersCompletedQuests__eventsCache", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage._BattlePassPoints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassPoints__battlePass", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.limited_ui.lui_tokens_storage._BattlePassPoints._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattlePassPoints"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage._BattlePassPoints._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattlePassPoints"
}

**Additional Topics:** Battle Logic, User Interface

### gui.limited_ui.lui_tokens_storage._BluePrintsAvailability

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BluePrintsAvailability__itemsCache", 
    "_getCallbacks", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage._BluePrintsAvailability._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BluePrintsAvailability"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage._BluePrintsAvailability._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BluePrintsAvailability"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_DailyMissionsCompletedCount__eventsCache", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.limited_ui.lui_tokens_storage._MinNonPremiumVehicleLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeCriteria"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage._MinVehicleLevel"
  ]
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.limited_ui.lui_tokens_storage._MinNonPremiumVehicleLevel._makeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._MinNonPremiumVehicleLevel"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MinUnlockedVehicleLevel__onUnlocksUpdate", 
    "_getCallbacks", 
    "_makeCriteria"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage._VehicleCondition"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel._MinUnlockedVehicleLevel__onUnlocksUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel._makeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._PermanentFalse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage._PermanentFalse._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._PermanentFalse"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage._PersonalMissionsActive

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PersonalMissionsActive__eventsCache", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.limited_ui.lui_tokens_storage._PersonalMissionsActive._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._PersonalMissionsActive"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage._PersonalMissionsActive._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._PersonalMissionsActive"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PersonalReservesAvailability__goodiesCache", 
    "_PersonalReservesAvailability__itemsCache", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage._VehicleCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleCondition__criteria", 
    "_VehicleCondition__itemsCache", 
    "_getValue", 
    "_makeCriteria", 
    "criteria", 
    "initialize"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._VehicleCondition._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleCondition"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._VehicleCondition._makeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleCondition"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._VehicleCondition.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleCondition"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._VehicleCondition.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleCondition"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehicleInventoryCondition__vehicleUpdater", 
    "_clear", 
    "_getEvents", 
    "_getValue", 
    "activate", 
    "deactivate", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage._VehicleCondition"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition"
}

**Additional Topics:** User Interface, Vehicles

### gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_WereRealMoneyExpenses__REAL_MONEY_EXPENSES_ENTITLEMENT", 
    "_WereRealMoneyExpenses__itemsCache", 
    "_WereRealMoneyExpenses__updateEntitlements", 
    "_getCallbacks", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses._WereRealMoneyExpenses__updateEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entitlements)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.chain"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tokens_storage.chain"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.collectLimitedUITokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.getTokensInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.getTypeOfCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tokens_storage.registerLimitedUITokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokensInfos)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel - **INHERITS** -> gui.limited_ui.lui_tokens_storage._VehicleCondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel._makeCriteria (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel._getCallbacks (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel._MinUnlockedVehicleLevel__onUnlocksUpdate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isPaused (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getState (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isActive (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isBought (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.isVisible (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition - **INHERITS** -> gui.limited_ui.lui_tokens_storage._VehicleCondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.activate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.finalize (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition._clear (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.deactivate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.initialize (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses - **INHERITS** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses._getCallbacks (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses._WereRealMoneyExpenses__updateEntitlements (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.chain - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.chain.from_iterable (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.chain - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.chain.next (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleCondition - **INHERITS** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._VehicleCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleCondition._makeCriteria (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleCondition._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleCondition - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage._VehicleCondition.criteria (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage._VehicleCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleCondition.initialize (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._PermanentFalse - **INHERITS** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._PermanentFalse - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._PermanentFalse._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo.tokenID (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo._make (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo.args (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo.clazz (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo._replace (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo._asdict (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount - **INHERITS** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability - **INHERITS** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.fini (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.init (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isActive (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._PersonalMissionsActive - **INHERITS** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._PersonalMissionsActive - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._PersonalMissionsActive._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._PersonalMissionsActive - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._PersonalMissionsActive._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getGroups (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.IEventsCache.prefetcher (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.fini (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.IEventsCache.questsProgress (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getCompensation (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.IEventsCache.isStarted (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.start (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.IEventsCache.waitForSync (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.stop (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.init (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.clear (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getRentAction (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getActions (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.update (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getItemAction (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.fini (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.clear (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.init (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._MinNonPremiumVehicleLevel - **INHERITS** -> gui.limited_ui.lui_tokens_storage._MinVehicleLevel (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._MinNonPremiumVehicleLevel - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._MinNonPremiumVehicleLevel._makeCriteria (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BluePrintsAvailability - **INHERITS** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._BluePrintsAvailability - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._BluePrintsAvailability._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BluePrintsAvailability - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._BluePrintsAvailability._getCallbacks (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests - **INHERITS** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.limited_ui.lui_tokens_storage - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.limited_ui.lui_tokens_storage._BattlePassPoints - **INHERITS** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._BattlePassPoints - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._BattlePassPoints._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BattlePassPoints - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._BattlePassPoints._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._BattleCountCondition - **INHERITS** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._BattleCountCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._BattleCountCondition._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BattleCountCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._BattleCountCondition._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BattleCountCondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._BattleCountCondition._BattleCountCondition__onSyncCompleted (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition.activate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition._getCallbacks (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition.tokenID (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition._clear (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition._update (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition.initialize (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition._LimitedUICondition__subscribe (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition._LimitedUICondition__unsubscribe (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition.finalize (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition.deactivate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition.value (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevCategoryData (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevTrophy (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevTrophy (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getProgress (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getTrophiesAchievements (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevCategoryData (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getShowHint (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.setShowHint (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getCurrentScore (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getTotalScore (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getAchievementByID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IAchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount - **INHERITS** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._PermanentTrue - **INHERITS** -> gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._PermanentTrue - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._PermanentTrue._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.getInstance (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.clear (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__update (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__updateCache (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.subscribe (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.unsubscribe (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__activate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__clearCache (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__deactivate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__updateActivity (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.limited_ui.lui_tokens_storage - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.limited_ui.lui_tokens_storage.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.IItemsCache - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.IItemsCache.waitForSync (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IItemsCache - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.IItemsCache.items (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IItemsCache - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tokens_storage.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IItemsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IItemsCache.update (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IItemsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IItemsCache.fini (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IItemsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IItemsCache.init (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IItemsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.limited_ui.lui_tokens_storage._MinVehicleLevel - **INHERITS** -> gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._MinVehicleLevel - **DECLARES_METHOD** -> gui.limited_ui.lui_tokens_storage._MinVehicleLevel._makeCriteria (Runtime class dictionary)