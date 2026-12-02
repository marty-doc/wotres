# gui.battle_results.service

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_results.service
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:42

## Objects

### gui.battle_results.service

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/service.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BaseStateObserver", 
    "BattleResultsGetter", 
    "BattleResultsService", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "IAppLoader", 
    "IBattleMattersController", 
    "IBattleResultStatsCtrl", 
    "IBattleResultsService", 
    "IBattleSessionProvider", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "PREMIUM_STATE", 
    "PREMIUM_TYPE", 
    "PlayerAccount", 
    "PlayerSatisfactionRating", 
    "PlayerSatisfactionRatingProcessor", 
    "PostBattleResultsStateMixin", 
    "PremiumBonusApplier", 
    "RegularStatsComposer", 
    "SoftException", 
    "SystemMessages", 
    "WindowLayer", 
    "_PostBattleFakeData", 
    "_PostBattleStatesObserver", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "collectBattleResultStatsCtrl", 
    "context", 
    "createStatsCtrl", 
    "decorators", 
    "dependency", 
    "emblems", 
    "event_dispatcher", 
    "events", 
    "g_eventBus", 
    "g_pbsFakeData", 
    "getLobbyStateMachine", 
    "isDeveloperFunc", 
    "logging", 
    "pushNoBattleResultsDataMessage", 
    "renewableSubscriptionsConfigSchema", 
    "reusable", 
    "stored_sorting", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BaseStateObserver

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BaseStateObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BaseStateObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BaseStateObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BaseStateObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BaseStateObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.BattleResultsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsGetter._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsGetter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.BattleResultsGetter._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsGetter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.BattleResultsGetter._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsGetter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.BattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "_BattleResultsService__appliedAddXPBonus", 
    "_BattleResultsService__battleResults", 
    "_BattleResultsService__buy", 
    "_BattleResultsService__eventsManager", 
    "_BattleResultsService__getAdditionalXPBattles", 
    "_BattleResultsService__handleLobbyViewLoaded", 
    "_BattleResultsService__makePremiumState", 
    "_BattleResultsService__notifyBattleResultsPosted", 
    "_BattleResultsService__onAddXPBonusChanged", 
    "_BattleResultsService__onPremiumBought", 
    "_BattleResultsService__onViewLoaded", 
    "_BattleResultsService__playerSatisfactionRatings", 
    "_BattleResultsService__postStatistics", 
    "_BattleResultsService__showResults", 
    "_BattleResultsService__statsCtrls", 
    "_BattleResultsService__updateReusableInfo", 
    "_BattleResultsService__updateStatsCtrl", 
    "appLoader", 
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "battleMatters", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "itemsCache", 
    "lobbyContext", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "resetPlayerSatisfactionRatings", 
    "saveStatsSorting", 
    "sessionProvider", 
    "submitPlayerSatisfactionRating", 
    "waitForBattleResults", 
    "wotPlusController"
  ], 
  "bases": [
    "skeletons.gui.battle_results.IBattleResultsService"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService._BattleResultsService__getAdditionalXPBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService._BattleResultsService__handleLobbyViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService._BattleResultsService__makePremiumState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.service.BattleResultsService._BattleResultsService__notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.BattleResultsService._BattleResultsService__onAddXPBonusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService._BattleResultsService__onPremiumBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.service.BattleResultsService._BattleResultsService__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService._BattleResultsService__postStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reusableInfo, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService._BattleResultsService__showResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService._BattleResultsService__updateReusableInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService._BattleResultsService__updateStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.service.BattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.BattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.BattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.BattleResultsService.resetPlayerSatisfactionRatings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.BattleResultsService.waitForBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.BattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleMattersController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.service.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.service.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.service.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.service.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_results.service.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.battle_results.service.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.battle_results.service.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.battle_results.service.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

### gui.battle_results.service.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.service.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.battle_results.service.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.service.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.service.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.service.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.service.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.battle_results.service.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.service.IItemsCache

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

### gui.battle_results.service.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.service.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_results.service.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.service.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.service.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.service.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.IWotPlusController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.service.PREMIUM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BOUGHT", 
    "BUY_ENABLED", 
    "HAS_ALREADY", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.service.PlayerAccount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 173, 
  "attribute_names": [
    "_PlayerAccount__cancelCommands", 
    "_PlayerAccount__doCmd", 
    "_PlayerAccount__getRequestID", 
    "_PlayerAccount__onStreamCompletePredef", 
    "_doCmdInt", 
    "_doCmdInt2", 
    "_doCmdInt2Str", 
    "_doCmdInt3", 
    "_doCmdInt3Str", 
    "_doCmdInt4", 
    "_doCmdIntArr", 
    "_doCmdIntArrStrArr", 
    "_doCmdIntStr", 
    "_doCmdIntStrArr", 
    "_doCmdNoArgs", 
    "_doCmdStr", 
    "_doCmdStrArr", 
    "_initTimeCorrection", 
    "_prbEntity", 
    "_subscribeForStream", 
    "_synchronizeCacheDict", 
    "_synchronizeCacheSimpleValue", 
    "_synchronizeDisabledPersonalMissions", 
    "_synchronizeEventNotifications", 
    "_synchronizeServerSettings", 
    "_update", 
    "activateClanBooster", 
    "activateGoodie", 
    "activatePersonalMissionsSeason", 
    "addBlueprintFragment", 
    "addCrewBooks", 
    "addEquipment", 
    "banUnbanUser", 
    "changeEventEnqueueData", 
    "connectionMgr", 
    "createArenaFromQueue", 
    "deactivateClanBoosters", 
    "dequeueEventBattles", 
    "dequeueMapbox", 
    "dequeueMapsTraininig", 
    "dequeueRandom", 
    "dequeueRanked", 
    "dequeueWinback", 
    "dismountEnhancement", 
    "doActions", 
    "enqueueEventBattles", 
    "enqueueMapbox", 
    "enqueueMapsTraininig", 
    "enqueueRandom", 
    "enqueueRanked", 
    "enqueueWinback", 
    "exchangeBlueprintsSale", 
    "flushArenaRelations", 
    "getPersonalMissionReward", 
    "getPersonalMissionsQuestRewards", 
    "getServerSettings", 
    "getUnpackedEventsData", 
    "handleKeyEvent", 
    "hangarSpace", 
    "isInBattleQueue", 
    "lobbyContext", 
    "logUXEvents", 
    "logXMPPEvents", 
    "makeDenunciation", 
    "messenger_onActionByServer_chat2", 
    "objectsSelectionEnabled", 
    "onArenaCreated", 
    "onArenaJoinFailure", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCenterIsLongDisconnected", 
    "onClanInfoReceived", 
    "onCmdResponse", 
    "onCmdResponseExt", 
    "onDequeued", 
    "onEnqueueFailure", 
    "onEnqueued", 
    "onGlobalMapReply", 
    "onGlobalMapUpdate", 
    "onIGRTypeChanged", 
    "onKickedFromArena", 
    "onKickedFromPrebattle", 
    "onKickedFromQueue", 
    "onKickedFromServer", 
    "onPrebattleJoinFailure", 
    "onPrebattleJoined", 
    "onPrebattleLeft", 
    "onSendPrebattleInvites", 
    "onStreamComplete", 
    "onTokenReceived", 
    "onUnitBrowserError", 
    "onUnitBrowserResultsSet", 
    "onUnitBrowserResultsUpdate", 
    "onUnitCallOk", 
    "onUnitError", 
    "onUnitNotify", 
    "onUnitUpdate", 
    "pausePersonalMissions", 
    "pawnFreeAwardList", 
    "prb_acceptInvite", 
    "prb_assign", 
    "prb_assignGroup", 
    "prb_changeArena", 
    "prb_changeArenaVoip", 
    "prb_changeComment", 
    "prb_changeGameplaysMask", 
    "prb_changeOpenStatus", 
    "prb_changeRoundLength", 
    "prb_createDev", 
    "prb_createTraining", 
    "prb_declineInvite", 
    "prb_join", 
    "prb_kick", 
    "prb_leave", 
    "prb_notReady", 
    "prb_ready", 
    "prb_sendInvites", 
    "prb_swapGroupsWithinTeam", 
    "prb_swapTeams", 
    "prb_swapTeamsWithinGroup", 
    "prb_teamNotReady", 
    "prb_teamReady", 
    "processInvitations", 
    "receiveActiveArenas", 
    "receiveConversionResults", 
    "receiveMultipleOfferGifts", 
    "receiveNotification", 
    "receiveOfferGift", 
    "receivePrebattleRoster", 
    "receivePrebattles", 
    "receiveQueueInfo", 
    "receiveServerStats", 
    "registerWithPlayerSatisfactionMgr", 
    "reloadShop", 
    "removeEquipment", 
    "removeGoodie", 
    "requestAccountDossier", 
    "requestMapsTrainingInitialConfiguration", 
    "requestPlayerClanInfo", 
    "requestPlayerGlobalRating", 
    "requestPlayerInfo", 
    "requestPlayersGlobalRating", 
    "requestPrebattleRoster", 
    "requestPrebattles", 
    "requestPrebattlesByName", 
    "requestQueueInfo", 
    "requestServerStats", 
    "requestSingleToken", 
    "requestToken", 
    "requestVehicleDossier", 
    "requestWGMBalanceInfo", 
    "resetPersonalMissions", 
    "resyncDossiers", 
    "runQuest", 
    "selectPersonalMissions", 
    "sendNotificationReply", 
    "setEnhancement", 
    "setLanguage", 
    "setOfferBannerSeen", 
    "setServiceRecordCustomizations", 
    "showGUI", 
    "startWatchingReplay", 
    "submitPlayerSatisfactionRating", 
    "targetBlur", 
    "targetFocus", 
    "unlockPostProgressionTree", 
    "update", 
    "updatePrebattle", 
    "verifyFinPassword"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "ClientChat.ClientChat"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._PlayerAccount__cancelCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._PlayerAccount__doCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doCmdMethod, cmd, callback, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._PlayerAccount__getRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount._doCmdInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int_, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._doCmdInt2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._doCmdInt2Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._doCmdInt3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._doCmdInt3Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._doCmdInt4

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, int4, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._doCmdIntArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, arr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._doCmdIntArrStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, intArr, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._doCmdIntStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._doCmdIntStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._doCmdNoArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._doCmdStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._doCmdStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._initTimeCorrection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._subscribeForStream

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.PlayerAccount._synchronizeCacheDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repDict, diffDict, key, syncMode, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._synchronizeCacheSimpleValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountPropName, diffDict, key, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._synchronizeDisabledPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diffDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount._synchronizeEventNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.PlayerAccount._synchronizeServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diffDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Client-Server Communication

### gui.battle_results.service.PlayerAccount._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerEvents, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.activateClanBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterId, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Clans and Team Play

### gui.battle_results.service.PlayerAccount.activateGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.service.PlayerAccount.activatePersonalMissionsSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branches, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.addBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.addCrewBooks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.addEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.battle_results.service.PlayerAccount.banUnbanUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.changeEventEnqueueData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.createArenaFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.deactivateClanBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Clans and Team Play

### gui.battle_results.service.PlayerAccount.dequeueEventBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.PlayerAccount.dequeueMapbox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.dequeueMapsTraininig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.dequeueRandom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.dequeueRanked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.dequeueWinback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.dismountEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID, slot, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.doActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doActionsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.enqueueEventBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.PlayerAccount.enqueueMapbox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.enqueueMapsTraininig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapGeometryID, vehCompDescr, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.enqueueRandom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.enqueueRanked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.enqueueWinback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.exchangeBlueprintsSale

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.flushArenaRelations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.getPersonalMissionReward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.service.PlayerAccount.getPersonalMissionsQuestRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Missions and Objectives

### gui.battle_results.service.PlayerAccount.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### gui.battle_results.service.PlayerAccount.getUnpackedEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.PlayerAccount.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### gui.battle_results.service.PlayerAccount.isInBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.logUXEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.PlayerAccount.logXMPPEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intArr, strArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.PlayerAccount.makeDenunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, violatorKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.messenger_onActionByServer_chat2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.objectsSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onArenaCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onCenterIsLongDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLongDisconnected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onClanInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDBID, clanName, clanAbbrev, clanMotto, clanDescription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onCmdResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onCmdResponseExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr, ext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.onEnqueueFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.onGlobalMapReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onGlobalMapUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onIGRTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reasonCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onKickedFromPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reasonCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.onKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onPrebattleJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onPrebattleJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onPrebattleLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onSendPrebattleInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, name, clanDBID, clanAbbrev, prebattleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_results.service.PlayerAccount.onStreamComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, streamID, desc, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onUnitBrowserError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onUnitBrowserResultsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onUnitBrowserResultsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onUnitCallOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onUnitError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.onUnitNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_results.service.PlayerAccount.onUnitUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.pausePersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, personalMissionsIDs, questType, enable, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.pawnFreeAwardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questType, questID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_acceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_results.service.PlayerAccount.prb_assign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, roster, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_assignGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, roster, group, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_changeArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_changeArenaVoip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVoipChannels, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_changeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comment, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_changeGameplaysMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameplaysMask, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_changeOpenStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOpened, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_changeRoundLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roundLength, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_createDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_createTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_declineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_results.service.PlayerAccount.prb_join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID, clusterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_kick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_notReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_ready

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_sendInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_results.service.PlayerAccount.prb_swapGroupsWithinTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, groupA, groupB, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_swapTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_swapTeamsWithinGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_teamNotReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.prb_teamReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, force, gameplaysMask, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.processInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invitations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_results.service.PlayerAccount.receiveActiveArenas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenas)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.receiveConversionResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.receiveMultipleOfferGifts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.service.PlayerAccount.receiveNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_results.service.PlayerAccount.receiveOfferGift

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.service.PlayerAccount.receivePrebattleRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.receivePrebattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.receiveQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.receiveServerStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.registerWithPlayerSatisfactionMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.reloadShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.service.PlayerAccount.removeEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.battle_results.service.PlayerAccount.removeGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID, count, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.service.PlayerAccount.requestAccountDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount.requestMapsTrainingInitialConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.requestPlayerClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.requestPlayerGlobalRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount.requestPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount.requestPlayersGlobalRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount.requestPrebattleRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.requestPrebattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType, sort_key, idle, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount.requestPrebattlesByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType, idle, creatorMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount.requestQueueInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.service.PlayerAccount.requestServerStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount.requestSingleToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount.requestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount.requestVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehTypeCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount.requestWGMBalanceInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount.resetPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, personalMissionsIDs, questType, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.resyncDossiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullResync)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.runQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questType, questIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PlayerAccount.selectPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, personalMissionsIDs, questType, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.sendNotificationReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificationID, purge, actionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_results.service.PlayerAccount.setEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID, slot, enhancementID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.setLanguage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, language)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_results.service.PlayerAccount.setOfferBannerSeen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.service.PlayerAccount.setServiceRecordCustomizations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.battle_results.service.PlayerAccount.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.startWatchingReplay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.battle_results.service.PlayerAccount.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.targetBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.targetFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.unlockPostProgressionTree

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.service.PlayerAccount.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.updatePrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerAccount.verifyFinPassword

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, finPassword, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerAccount"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerSatisfactionRating

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PlayerSatisfactionRating._member_type_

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
  "owner_class": "gui.battle_results.service.PlayerSatisfactionRating"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_results.service.PlayerSatisfactionRatingProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_results.service.PlayerSatisfactionRatingProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PlayerSatisfactionRatingProcessor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.PostBattleResultsStateMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.PremiumBonusApplier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.service.PremiumBonusApplier._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PremiumBonusApplier"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.battle_results.service.PremiumBonusApplier._getMessagePrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PremiumBonusApplier"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.service.PremiumBonusApplier._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.PremiumBonusApplier"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.service.RegularStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onResultsPosted"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.RegularStatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service.RegularStatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.battle_results.service._PostBattleFakeData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PostBattleFakeData__itemsCache", 
    "getVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service._PostBattleFakeData.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service._PostBattleFakeData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.service._PostBattleStatesObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_results.service._PostBattleStatesObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service._PostBattleStatesObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_results.service._PostBattleStatesObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.service._PostBattleStatesObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_results.service._logger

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

### gui.battle_results.service.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_results.service.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.battle_results.service.createStatsCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusableInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.pushNoBattleResultsDataMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.service.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

## Relationships

- gui.battle_results.service._PostBattleStatesObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.battle_results.service._PostBattleStatesObserver - **DECLARES_METHOD** -> gui.battle_results.service._PostBattleStatesObserver.isObservingState (Runtime class dictionary)
- gui.battle_results.service._PostBattleStatesObserver - **DECLARES_METHOD** -> gui.battle_results.service._PostBattleStatesObserver.onEnterState (Runtime class dictionary)
- gui.battle_results.service.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.BaseStateObserver - **DECLARES_METHOD** -> gui.battle_results.service.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.battle_results.service.BaseStateObserver - **DECLARES_METHOD** -> gui.battle_results.service.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.battle_results.service.BaseStateObserver - **DECLARES_METHOD** -> gui.battle_results.service.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.battle_results.service.BaseStateObserver - **DECLARES_METHOD** -> gui.battle_results.service.BaseStateObserver.clear (Runtime class dictionary)
- gui.battle_results.service.BaseStateObserver - **DECLARES_METHOD** -> gui.battle_results.service.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.battle_results.service - **IMPORTS** -> gui.battle_results.stored_sorting (Runtime module namespace reference)
- gui.battle_results.service - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.battle_results.service._PostBattleFakeData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.service._PostBattleFakeData - **DECLARES_METHOD** -> gui.battle_results.service._PostBattleFakeData.getVehicle (Runtime class dictionary)
- gui.battle_results.service.PlayerSatisfactionRatingProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.battle_results.service.PlayerSatisfactionRatingProcessor - **DECLARES_METHOD** -> gui.battle_results.service.PlayerSatisfactionRatingProcessor._request (Runtime class dictionary)
- gui.battle_results.service.PlayerSatisfactionRating - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_results.service.PlayerSatisfactionRating - **DECLARES_METHOD** -> gui.battle_results.service.PlayerSatisfactionRating._member_type_ (Runtime class dictionary)
- gui.battle_results.service - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.battle_results.service.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.fini (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.init (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_PROPERTY** -> gui.battle_results.service.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isActive (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.battle_results.service.IBattleMattersController - **DECLARES_METHOD** -> gui.battle_results.service.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.battle_results.service.RegularStatsComposer - **INHERITS** -> gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.service.RegularStatsComposer - **DECLARES_METHOD** -> gui.battle_results.service.RegularStatsComposer.onResultsPosted (Runtime class dictionary)
- gui.battle_results.service.PREMIUM_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.service - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_results.service - **IMPORTS** -> gui.battle_results.emblems (Runtime module namespace reference)
- gui.battle_results.service - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.service.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.service.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.service.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.service.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.service.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.service.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.service.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_results.service.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.service.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- gui.battle_results.service.PlayerAccount - **INHERITS** -> ClientChat.ClientChat (Runtime class __bases__)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.enqueueRandom (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestVehicleDossier (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.activatePersonalMissionsSeason (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.sendNotificationReply (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.pausePersonalMissions (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_changeArena (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.resetPersonalMissions (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onKickedFromArena (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestMapsTrainingInitialConfiguration (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onPrebattleJoinFailure (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_sendInvites (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestQueueInfo (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_changeOpenStatus (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._subscribeForStream (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_createTraining (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdIntStr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestToken (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestPlayerInfo (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_swapTeams (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onEnqueued (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.activateGoodie (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.messenger_onActionByServer_chat2 (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.selectPersonalMissions (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_changeRoundLength (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_createDev (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.receiveOfferGift (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestPrebattlesByName (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.exchangeBlueprintsSale (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.receiveConversionResults (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.targetBlur (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.setEnhancement (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.showGUI (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._PlayerAccount__cancelCommands (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.dequeueMapbox (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._PlayerAccount__doCmd (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_notReady (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdInt (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdIntArrStrArr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._PlayerAccount__getRequestID (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.receiveNotification (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.processInvitations (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onUnitBrowserError (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.receivePrebattles (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onPrebattleLeft (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.logXMPPEvents (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_acceptInvite (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_assign (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.deactivateClanBoosters (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdStr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestSingleToken (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_swapTeamsWithinGroup (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.enqueueWinback (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdInt2 (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestWGMBalanceInfo (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.runQuest (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onKickedFromServer (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestPrebattles (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_changeGameplaysMask (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.dequeueRandom (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.receiveServerStats (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.setServiceRecordCustomizations (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.removeGoodie (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdNoArgs (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onUnitBrowserResultsSet (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.doActions (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onBecomePlayer (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_leave (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._synchronizeEventNotifications (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.updatePrebattle (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.reloadShop (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestPrebattleRoster (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.enqueueMapsTraininig (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.enqueueEventBattles (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._synchronizeDisabledPersonalMissions (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestPlayerClanInfo (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.getUnpackedEventsData (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdInt3Str (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.changeEventEnqueueData (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.startWatchingReplay (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.receivePrebattleRoster (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.receiveQueueInfo (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onUnitNotify (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.logUXEvents (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_teamNotReady (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._initTimeCorrection (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.objectsSelectionEnabled (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.handleKeyEvent (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._synchronizeServerSettings (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onPrebattleJoined (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdInt4 (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdInt3 (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdInt2Str (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_assignGroup (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.getPersonalMissionsQuestRewards (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.resyncDossiers (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.setOfferBannerSeen (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_teamReady (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onUnitBrowserResultsUpdate (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.dequeueRanked (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onUnitCallOk (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.verifyFinPassword (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onCmdResponse (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestServerStats (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onIGRTypeChanged (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_changeArenaVoip (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.targetFocus (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.isInBattleQueue (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.makeDenunciation (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onSendPrebattleInvites (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_changeComment (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestAccountDossier (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_join (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onArenaCreated (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.removeEquipment (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.receiveMultipleOfferGifts (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.unlockPostProgressionTree (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.dequeueWinback (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.receiveActiveArenas (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.activateClanBooster (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.addBlueprintFragment (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onDequeued (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._synchronizeCacheSimpleValue (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._update (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onGlobalMapUpdate (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.getPersonalMissionReward (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onTokenReceived (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onArenaJoinFailure (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onCmdResponseExt (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_declineInvite (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onClanInfoReceived (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_kick (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.enqueueRanked (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onUnitUpdate (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_swapGroupsWithinTeam (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdStrArr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.dismountEnhancement (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestPlayersGlobalRating (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.dequeueMapsTraininig (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.flushArenaRelations (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onBecomeNonPlayer (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.setLanguage (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_PROPERTY** -> gui.battle_results.service.PlayerAccount._prbEntity (Runtime property descriptor)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onKickedFromPrebattle (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.dequeueEventBattles (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.update (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.createArenaFromQueue (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onEnqueueFailure (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.addCrewBooks (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._synchronizeCacheDict (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.getServerSettings (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.prb_ready (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onStreamComplete (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onCenterIsLongDisconnected (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.pawnFreeAwardList (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdIntArr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.requestPlayerGlobalRating (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.enqueueMapbox (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onUnitError (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.addEquipment (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.banUnbanUser (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount._doCmdIntStrArr (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onGlobalMapReply (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.onKickedFromQueue (Runtime class dictionary)
- gui.battle_results.service.PlayerAccount - **DECLARES_METHOD** -> gui.battle_results.service.PlayerAccount.registerWithPlayerSatisfactionMgr (Runtime class dictionary)
- gui.battle_results.service.PostBattleResultsStateMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.service - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.battle_results.service - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_results.service.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.init (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.service.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.service.PremiumBonusApplier - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.battle_results.service.PremiumBonusApplier - **DECLARES_METHOD** -> gui.battle_results.service.PremiumBonusApplier._request (Runtime class dictionary)
- gui.battle_results.service.PremiumBonusApplier - **DECLARES_METHOD** -> gui.battle_results.service.PremiumBonusApplier._getMessagePrefix (Runtime class dictionary)
- gui.battle_results.service.PremiumBonusApplier - **DECLARES_METHOD** -> gui.battle_results.service.PremiumBonusApplier._errorHandler (Runtime class dictionary)
- gui.battle_results.service.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.service.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.service.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.service.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.service.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.service.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.service.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.service.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.service.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.service.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.service.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.service.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.service.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.service.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.service.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.service - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.battle_results.service.BattleResultsGetter - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.battle_results.service.BattleResultsGetter - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsGetter._successHandler (Runtime class dictionary)
- gui.battle_results.service.BattleResultsGetter - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsGetter._request (Runtime class dictionary)
- gui.battle_results.service.BattleResultsGetter - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsGetter._errorHandler (Runtime class dictionary)
- gui.battle_results.service.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.battle_results.service - **IMPORTS** -> gui.battle_results.reusable (Runtime module namespace reference)
- gui.battle_results.service - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_results.service.BattleResultsService - **INHERITS** -> skeletons.gui.battle_results.IBattleResultsService (Runtime class __bases__)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.waitForBattleResults (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService._BattleResultsService__postStatistics (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService._BattleResultsService__onPremiumBought (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService._BattleResultsService__handleLobbyViewLoaded (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService._BattleResultsService__notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService._BattleResultsService__updateStatsCtrl (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService._BattleResultsService__onAddXPBonusChanged (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.init (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.resetPlayerSatisfactionRatings (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService._BattleResultsService__showResults (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService._BattleResultsService__onViewLoaded (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService._BattleResultsService__getAdditionalXPBattles (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService._BattleResultsService__makePremiumState (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService._BattleResultsService__updateReusableInfo (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.service.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.service.BattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getState (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getTier (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.battle_results.service.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.service.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.battle_results.service.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.service.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.battle_results.service.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.battle_results.service.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.battle_results.service.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.battle_results.service - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.battle_results.service - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.battle_results.service - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.battle_results.service - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.service - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.service._PostBattleFakeData (Instance found in module global namespace)
- gui.battle_results.service - **IMPORTS** -> gui.battle_results.context (Runtime module namespace reference)
- gui.battle_results.service.IBattleResultStatsCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- gui.battle_results.service.IBattleResultStatsCtrl - **DECLARES_PROPERTY** -> gui.battle_results.service.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- gui.battle_results.service.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.service.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.changeSpace (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.createBattle (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.attachCursor (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.fini (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.createLobby (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.detachCursor (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.showLobby (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.syncCursor (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.init (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.getApp (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.handleKey (Runtime class dictionary)
- gui.battle_results.service.IAppLoader - **DECLARES_METHOD** -> gui.battle_results.service.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.battle_results.service.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.service.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.service.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.service.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.service.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.service.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)