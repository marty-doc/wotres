# comp7.gui.impl.lobby.meta_view.meta_root_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.meta_view.meta_root_view
- **Objects:** 350
- **Updated:** 2026-12-02 10:58:18

## Objects

### comp7.gui.impl.lobby.meta_view.meta_root_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "BaseStateObserver", 
    "COMP7_TOOLTIPS", 
    "Comp7SelectableRewardManager", 
    "IComp7Controller", 
    "IComp7ShopController", 
    "IGuiLoader", 
    "IOffersDataProvider", 
    "LeaderboardPage", 
    "MetaRootView", 
    "MetaRootViews", 
    "ProgressionPage", 
    "R", 
    "RankRewardsPage", 
    "RootViewModel", 
    "SeasonName", 
    "SeasonState", 
    "ShopControllerStatus", 
    "ShopPage", 
    "TabModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "WeeklyQuestsPage", 
    "YearState", 
    "YearlyRewardsPage", 
    "YearlyStatisticsPage", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "comp7_core_model_helpers", 
    "createTooltipData", 
    "dependency", 
    "findFirst", 
    "g_eventDispatcher", 
    "getComp7MetaSoundSpace", 
    "getLobbyStateMachine", 
    "hasUnseenProduct", 
    "logging", 
    "playComp7MetaViewTabSound", 
    "showComp7AllRewardsSelectionWindow", 
    "showComp7MetaRootTab", 
    "showHangar", 
    "typing", 
    "visitor"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.BackportTooltipWindow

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

### comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.meta_root_view.COMP7_TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7SelectableRewardManager__getTokenGiftCount", 
    "_FEATURE", 
    "_offersDataProvider", 
    "getBonusOfferToken", 
    "getGiftCount", 
    "getGiftCountPerToken", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getBonusOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getGiftCountPerToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "buyProduct", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "isShopEnabled", 
    "onDataUpdated", 
    "onShopStateChanged", 
    "validateCachedProducts"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.buyProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.getProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.hasNewDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.hasNewProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.isShopEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.validateCachedProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, Security and Validation

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_LeaderboardPage__comp7Controller", 
    "_LeaderboardPage__connectionMgr", 
    "_LeaderboardPage__elitePosition", 
    "_LeaderboardPage__getRecordModel", 
    "_LeaderboardPage__getTableRecords", 
    "_LeaderboardPage__isResultExpected", 
    "_LeaderboardPage__lastUpdateTime", 
    "_LeaderboardPage__loadingStateManager", 
    "_LeaderboardPage__onRanksConfigChanged", 
    "_LeaderboardPage__onRefresh", 
    "_LeaderboardPage__requestRecords", 
    "_LeaderboardPage__requestedPageData", 
    "_LeaderboardPage__updateCommonRemoteData", 
    "_LeaderboardPage__updateData", 
    "_LeaderboardPage__updatePersonalData", 
    "_LeaderboardPage__updateRecords", 
    "_getEvents", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "pageId", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__getRecordModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__getTableRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__isResultExpected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, generation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__onRanksConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__onRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__requestRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updateCommonRemoteData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updatePersonalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updateRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, records)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MetaRootView__addListeners", 
    "_MetaRootView__clearPages", 
    "_MetaRootView__comp7Controller", 
    "_MetaRootView__comp7ShopController", 
    "_MetaRootView__currentPage", 
    "_MetaRootView__guiLoader", 
    "_MetaRootView__initPages", 
    "_MetaRootView__offersProvider", 
    "_MetaRootView__onClose", 
    "_MetaRootView__onLoadingParams", 
    "_MetaRootView__onOfflineStatusUpdated", 
    "_MetaRootView__onScheduleUpdated", 
    "_MetaRootView__onShopDataUpdated", 
    "_MetaRootView__onShopStateChanged", 
    "_MetaRootView__onSideBarTabChanged", 
    "_MetaRootView__onStatusUpdated", 
    "_MetaRootView__onViewStatusChanged", 
    "_MetaRootView__pages", 
    "_MetaRootView__products", 
    "_MetaRootView__removeListeners", 
    "_MetaRootView__tabId", 
    "_MetaRootView__updateTabs", 
    "_MetaRootView__updateWeeklyQuestsClaimRewardsModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createContextMenu", 
    "createToolTip", 
    "createToolTipContent", 
    "getPageById", 
    "isObservingState", 
    "onEnterState", 
    "switchPage", 
    "tabId", 
    "updateTabNotifications", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__clearPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__currentPage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__initPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onOfflineStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onScheduleUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onShopDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onShopStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onSideBarTabChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__updateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__updateWeeklyQuestsClaimRewardsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.getPageById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.switchPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.updateTabNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootViews._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootViews"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_ProgressionPage__c11n", 
    "_ProgressionPage__comp7Controller", 
    "_ProgressionPage__itemsCache", 
    "_ProgressionPage__onClientUpdated", 
    "_ProgressionPage__onCustomizationProgressShown", 
    "_ProgressionPage__onOpenCustomization", 
    "_ProgressionPage__onOpenVehicleStats", 
    "_ProgressionPage__onProgressionDataUpdate", 
    "_ProgressionPage__onRankRewardsPageOpen", 
    "_ProgressionPage__onRefresh", 
    "_ProgressionPage__onSelectDay", 
    "_ProgressionPage__populateCustomizationTasksModels", 
    "_ProgressionPage__setCurrentScore", 
    "_ProgressionPage__setLeaderBoardAsyncData", 
    "_ProgressionPage__setRanksItems", 
    "_ProgressionPage__updateCustomizationTasks", 
    "_ProgressionPage__updateDailyStats", 
    "_ProgressionPage__updateDailyVehicleStats", 
    "_ProgressionPage__updateData", 
    "_ProgressionPage__updateProgressionData", 
    "_ProgressionPage__updateQualificationData", 
    "_ProgressionPage__updateSeasonStats", 
    "_ProgressionPage__updateSeasonVehicleStats", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onCustomizationProgressShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onOpenCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onOpenVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onProgressionDataUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onRankRewardsPageOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onSelectDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__populateCustomizationTasksModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__setCurrentScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__setLeaderBoardAsyncData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__setRanksItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateCustomizationTasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateDailyStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateDailyVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateQualificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateSeasonStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateSeasonVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.ranksConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_RankRewardsPage__bonusData", 
    "_RankRewardsPage__c11nService", 
    "_RankRewardsPage__comp7Controller", 
    "_RankRewardsPage__eventsCache", 
    "_RankRewardsPage__itemIndex", 
    "_RankRewardsPage__itemsCache", 
    "_RankRewardsPage__onEventsSyncCompleted", 
    "_RankRewardsPage__onPreviewOpen", 
    "_RankRewardsPage__onQualificationStateUpdated", 
    "_RankRewardsPage__onRankUpdated", 
    "_RankRewardsPage__onRanksConfigChanged", 
    "_RankRewardsPage__periodicQuests", 
    "_RankRewardsPage__rankQuests", 
    "_RankRewardsPage__setQualificationState", 
    "_RankRewardsPage__setRank", 
    "_RankRewardsPage__setRankRewards", 
    "_RankRewardsPage__setRanksData", 
    "_RankRewardsPage__setRewards", 
    "_RankRewardsPage__updateQuests", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "itemIndex", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onEventsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onPreviewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onQualificationStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onRankUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onRanksConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setQualificationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qualificationModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemModel, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRankRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemModel, division)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRanksData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemModel, bonusData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__updateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.itemIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.ranksConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_initialize", 
    "claimRewardsModel", 
    "getClaimRewardsModelType", 
    "getLeaderboardModelType", 
    "getPageViewId", 
    "getProgressionModelType", 
    "getRankRewardsModelType", 
    "getScheduleInfoType", 
    "getShopModelType", 
    "getSidebarType", 
    "getWeeklyQuestsModelType", 
    "getYearlyRewardsModelType", 
    "getYearlyStatisticsModelType", 
    "leaderboardModel", 
    "onClose", 
    "progressionModel", 
    "rankRewardsModel", 
    "scheduleInfo", 
    "setPageViewId", 
    "shopModel", 
    "sidebar", 
    "weeklyQuestsModel", 
    "yearlyRewardsModel", 
    "yearlyStatisticsModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.claimRewardsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getClaimRewardsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getLeaderboardModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getPageViewId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getProgressionModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getRankRewardsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getScheduleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getShopModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getSidebarType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getWeeklyQuestsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getYearlyRewardsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getYearlyStatisticsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.leaderboardModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.progressionModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.rankRewardsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.scheduleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.setPageViewId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.shopModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.sidebar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.weeklyQuestsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.yearlyRewardsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.yearlyStatisticsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonName"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "END", 
    "ENDSOON", 
    "JUSTSTARTED", 
    "NOTSTARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopControllerStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DATA_READY", 
    "ERROR", 
    "IDLE", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopControllerStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopControllerStatus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "_ShopPage__BLUR_INTENSITY", 
    "_ShopPage__DEFAULT_PRODUCT_SELECTOR_NAME", 
    "_ShopPage__appLoader", 
    "_ShopPage__blur", 
    "_ShopPage__c11nService", 
    "_ShopPage__checkComparisonBasketState", 
    "_ShopPage__comp7Controller", 
    "_ShopPage__comp7ShopController", 
    "_ShopPage__comparisonBasket", 
    "_ShopPage__currentItemCD", 
    "_ShopPage__currentPreviewStyle", 
    "_ShopPage__currentPreviewVehicle", 
    "_ShopPage__disableBackgroundAlpha", 
    "_ShopPage__getFirstNotPurchasedProduct", 
    "_ShopPage__getStartProductCD", 
    "_ShopPage__goToPreview", 
    "_ShopPage__goToStyle", 
    "_ShopPage__goToVehicle", 
    "_ShopPage__guiItemsFactory", 
    "_ShopPage__hangarSpace", 
    "_ShopPage__hangarVehId", 
    "_ShopPage__hideWaiting", 
    "_ShopPage__isRefferalStateLoaded", 
    "_ShopPage__itemsCache", 
    "_ShopPage__onAddToVehicleCompare", 
    "_ShopPage__onDataUpdated", 
    "_ShopPage__onHeroStateChanged", 
    "_ShopPage__onProductSeen", 
    "_ShopPage__onProductSelect", 
    "_ShopPage__onShopStateChanged", 
    "_ShopPage__onSyncCompleted", 
    "_ShopPage__openPurchaseView", 
    "_ShopPage__openRestoreView", 
    "_ShopPage__processData", 
    "_ShopPage__productCdToCode", 
    "_ShopPage__productItems", 
    "_ShopPage__productSelectorMethods", 
    "_ShopPage__productSetterMethods", 
    "_ShopPage__products", 
    "_ShopPage__requestStatus", 
    "_ShopPage__rotationHelper", 
    "_ShopPage__selectEquipment", 
    "_ShopPage__selectInitialItem", 
    "_ShopPage__selectProduct", 
    "_ShopPage__selectStyle", 
    "_ShopPage__selectVehicle", 
    "_ShopPage__showWaiting", 
    "_ShopPage__sortingKey", 
    "_ShopPage__switchCameraToDefault", 
    "_ShopPage__switchComparisonBasketState", 
    "_ShopPage__switchToErrorState", 
    "_ShopPage__switchToSuccessState", 
    "_ShopPage__switchVehicleToDefault", 
    "_ShopPage__updateData", 
    "_ShopPage__updateProductDiscounts", 
    "_ShopPage__updateProductsData", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "currentItemCD", 
    "finalize", 
    "initialize", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__checkComparisonBasketState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__disableBackgroundAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__getFirstNotPurchasedProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, products)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__getStartProductCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, products)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__goToPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__goToStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__goToVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__isRefferalStateLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onAddToVehicleCompare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onHeroStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onProductSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onProductSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onShopStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__openPurchaseView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__openRestoreView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__processData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectInitialItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__showWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__sortingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, product)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__switchComparisonBasketState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__switchToErrorState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__switchToSuccessState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__updateProductDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__updateProductsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shopModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.currentItemCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.ranksConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getHasNotification", 
    "getId", 
    "setHasNotification", 
    "setId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.getHasNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.setHasNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_WeeklyQuestsPage__comp7Controller", 
    "_WeeklyQuestsPage__comp7WeeklyQuestsCtrl", 
    "_WeeklyQuestsPage__getClaimWeeklyRewardButtonState", 
    "_WeeklyQuestsPage__onAnimationEnd", 
    "_WeeklyQuestsPage__onGoToRewardsSelection", 
    "_WeeklyQuestsPage__onWeeklyQuestsUpdated", 
    "_WeeklyQuestsPage__setProgressAnimationToBeShown", 
    "_WeeklyQuestsPage__sliceOffCompletedWeeksExceptLast", 
    "_WeeklyQuestsPage__tooltipDataById", 
    "_WeeklyQuestsPage__updateData", 
    "_WeeklyQuestsPage__updateProgressPointModels", 
    "_WeeklyQuestsPage__updateQuestCardModels", 
    "_WeeklyQuestsPage__updateRewardsInTooltips", 
    "_getEvents", 
    "createToolTip", 
    "finalize", 
    "initialize", 
    "pageId", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__getClaimWeeklyRewardButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__onAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Animation, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__onGoToRewardsSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__onWeeklyQuestsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__setProgressAnimationToBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, numCompletedBattleQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Animation, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__sliceOffCompletedWeeksExceptLast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (weeklyQuests, questsPerWeek)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateProgressPointModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenQuests, numBattleQuestsToCompleteByTokenQuestIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateQuestCardModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sortedBattleQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateRewardsInTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID, packedBonuses, tooltipsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "FINISHED", 
    "NOTSTARTED", 
    "OFFSEASON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_YearlyRewardsPage__areActualSeasonPointsReceived", 
    "_YearlyRewardsPage__bonusData", 
    "_YearlyRewardsPage__c11nService", 
    "_YearlyRewardsPage__comp7Controller", 
    "_YearlyRewardsPage__fillRewards", 
    "_YearlyRewardsPage__getRewardStateForCard", 
    "_YearlyRewardsPage__isYearlyAnimationSeen", 
    "_YearlyRewardsPage__itemsCache", 
    "_YearlyRewardsPage__onConfigChanged", 
    "_YearlyRewardsPage__onEntitlementsUpdated", 
    "_YearlyRewardsPage__onGoToRewardsSelection", 
    "_YearlyRewardsPage__onQualificationStateUpdated", 
    "_YearlyRewardsPage__onRankUpdated", 
    "_YearlyRewardsPage__onRanksConfigChanged", 
    "_YearlyRewardsPage__onRewardsConfigChanged", 
    "_YearlyRewardsPage__onSeasonPointsReloaded", 
    "_YearlyRewardsPage__onSeasonPointsUpdated", 
    "_YearlyRewardsPage__onStylePreviewOpen", 
    "_YearlyRewardsPage__onSyncCompleted", 
    "_YearlyRewardsPage__onVehiclePreviewOpen", 
    "_YearlyRewardsPage__setCardSeasonPoints", 
    "_YearlyRewardsPage__setCardVehicleData", 
    "_YearlyRewardsPage__setCards", 
    "_YearlyRewardsPage__setCommonData", 
    "_YearlyRewardsPage__setInitialAnimationViewed", 
    "_YearlyRewardsPage__setLegendData", 
    "_YearlyRewardsPage__setSeasonData", 
    "_YearlyRewardsPage__setYearlyAnimationSeen", 
    "_YearlyRewardsPage__settingsCore", 
    "_YearlyRewardsPage__showStylePreview", 
    "_YearlyRewardsPage__tooltips", 
    "_YearlyRewardsPage__updateAllData", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__areActualSeasonPointsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__fillRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardModel, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__getRewardStateForCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardSeasonPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__isYearlyAnimationSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onEntitlementsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onGoToRewardsSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onQualificationStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onRankUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onRanksConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onRewardsConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsReloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onStylePreviewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onVehiclePreviewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCardSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cardModel, cardSeasonPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCardVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setInitialAnimationViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setLegendData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setYearlyAnimationSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__showStylePreview

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__updateAllData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.ranksConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_YearlyStatisticsPage__comp7Controller", 
    "_YearlyStatisticsPage__fillSeasonCard", 
    "_YearlyStatisticsPage__getBattlesCountValue", 
    "_YearlyStatisticsPage__getRatingValue", 
    "_YearlyStatisticsPage__invalidateCurrentSeasonCard", 
    "_YearlyStatisticsPage__isSeasonPointsReceived", 
    "_YearlyStatisticsPage__itemsCache", 
    "_YearlyStatisticsPage__onDossierReceived", 
    "_YearlyStatisticsPage__onGoToSeasonStatistics", 
    "_YearlyStatisticsPage__onRatingUpdated", 
    "_YearlyStatisticsPage__setPlayerStatistics", 
    "_YearlyStatisticsPage__updateSeasonModels", 
    "_getEvents", 
    "finalize", 
    "initialize", 
    "pageId", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__fillSeasonCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonCard, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__getBattlesCountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (season, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__getRatingValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hasRankReceived, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__invalidateCurrentSeasonCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Security and Validation

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__isSeasonPointsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__onDossierReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__onGoToSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__onRatingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__setPlayerStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonStatisticsModel, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__updateSeasonModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### comp7.gui.impl.lobby.meta_view.meta_root_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.meta_root_view.getComp7MetaSoundSpace

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.hasUnseenProduct

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (products)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.meta_root_view.playComp7MetaViewTabSound

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.meta_root_view.showComp7AllRewardsSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- comp7.gui.impl.lobby.meta_view.meta_root_view.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getBonusOfferToken (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getGiftCountPerToken (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **INHERITS** -> comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__getRecordModel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__onRanksConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updatePersonalData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updateCommonRemoteData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updateRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__requestRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__onRefresh (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__getTableRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__isResultExpected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.onStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.onExitState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.isObservingState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.onEnterState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonName - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onViewStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__initPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onScheduleUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.getPageById (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onShopDataUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__updateTabs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onOfflineStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__clearPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.isObservingState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__currentPage (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__updateWeeklyQuestsClaimRewardsModel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.onEnterState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.switchPage (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.updateTabNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onSideBarTabChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onShopStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.COMP7_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **INHERITS** -> comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__onGoToSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__invalidateCurrentSeasonCard (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__fillSeasonCard (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__getBattlesCountValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__isSeasonPointsReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__setPlayerStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__onDossierReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__updateSeasonModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__getRatingValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__onRatingUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopControllerStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopControllerStatus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopControllerStatus._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **INHERITS** -> comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__setLeaderBoardAsyncData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__populateCustomizationTasksModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onOpenVehicleStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onCustomizationProgressShown (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onProgressionDataUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateSeasonVehicleStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateDailyStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onRankRewardsPageOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateSeasonStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateQualificationData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onRefresh (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateCustomizationTasks (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onOpenCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onClientUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__setRanksItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateDailyVehicleStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onSelectDay (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootViews - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootViews._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewFlags - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ViewFlags.getViewType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.buyProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.getProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view - **IMPORTS** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.meta_root_view - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.update (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getOffer (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isSynced (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.start (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.getHasNotification (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.getId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.setId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.setHasNotification (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **INHERITS** -> comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__processData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onProductSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onProductSelect (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onAddToVehicleCompare (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__switchToErrorState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onHeroStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__switchToSuccessState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onShopStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__getStartProductCD (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__isRefferalStateLoaded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__goToStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__openPurchaseView (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__hideWaiting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__goToVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__updateProductsData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onSyncCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__disableBackgroundAlpha (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__checkComparisonBasketState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__goToPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__showWaiting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onDataUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__getFirstNotPurchasedProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__openRestoreView (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectInitialItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.currentItemCD (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__sortingKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__switchComparisonBasketState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__updateProductDiscounts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **INHERITS** -> comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__onAnimationEnd (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__setProgressAnimationToBeShown (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateQuestCardModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__getClaimWeeklyRewardButtonState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateRewardsInTooltips (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__onWeeklyQuestsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__onGoToRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__sliceOffCompletedWeeksExceptLast (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateProgressPointModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getYearlyRewardsModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.rankRewardsModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.scheduleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.leaderboardModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getScheduleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.setPageViewId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getLeaderboardModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getWeeklyQuestsModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.claimRewardsModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getShopModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.sidebar (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getRankRewardsModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getYearlyStatisticsModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.weeklyQuestsModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.shopModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.yearlyStatisticsModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getSidebarType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.yearlyRewardsModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getPageViewId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getClaimRewardsModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.progressionModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getProgressionModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **INHERITS** -> comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setLegendData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onRewardsConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__showStylePreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsReloaded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCardVehicleData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onSyncCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setYearlyAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onVehiclePreviewOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onGoToRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCardSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setSeasonData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onRanksConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__isYearlyAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setInitialAnimationViewed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onStylePreviewOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCommonData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__getRewardStateForCard (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onEntitlementsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onRankUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onQualificationStateUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__updateAllData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__areActualSeasonPointsReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__fillRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **INHERITS** -> comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__updateQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onEventsSyncCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRankRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onRanksConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onQualificationStateUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onPreviewOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onRankUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRanksData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.itemIndex (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setQualificationState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.scale (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.resourceManager (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.uiLogger (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.formatters (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.layoutManager (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.windowsManager (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.systemLocale (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.tutorial (Runtime property descriptor)