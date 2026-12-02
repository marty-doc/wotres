# comp7.gui.game_control.comp7_weekly_quests_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/comp7.gui.game_control.comp7_weekly_quests_controller
- **Objects:** 195
- **Updated:** 2026-12-02 10:58:04

## Objects

### comp7.gui.game_control.comp7_weekly_quests_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CallbackDelayer", 
    "Comp7ParsedQuestID", 
    "Comp7QuestType", 
    "Comp7WeeklyQuestsController", 
    "Event", 
    "EventManager", 
    "IComp7Controller", 
    "IComp7WeeklyQuestsController", 
    "IEventsCache", 
    "IGlobalListener", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "_Comp7WeeklyQuests", 
    "_Comp7WeeklyQuestsInErrorState", 
    "_filterAndAppend", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "isWeeklyRewardClaimed", 
    "logging", 
    "partial", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7ParsedQuestID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7ParsedQuestID__questIDMatcher", 
    "extraInfo", 
    "questType", 
    "season"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7ParsedQuestID._Comp7ParsedQuestID__questIDMatcher

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7ParsedQuestID"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVITY", 
    "PERIODIC", 
    "RANKS", 
    "TOKENS", 
    "WEEKLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isVisible"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Comp7WeeklyQuestsController__addListeners", 
    "_Comp7WeeklyQuestsController__comp7Controller", 
    "_Comp7WeeklyQuestsController__eventsCache", 
    "_Comp7WeeklyQuestsController__getUpdatedQuests", 
    "_Comp7WeeklyQuestsController__itemsCache", 
    "_Comp7WeeklyQuestsController__offersProvider", 
    "_Comp7WeeklyQuestsController__onComp7StatusUpdated", 
    "_Comp7WeeklyQuestsController__onEventsCacheSyncCompleted", 
    "_Comp7WeeklyQuestsController__onOffersUpdated", 
    "_Comp7WeeklyQuestsController__onPrbDispatcherCreated", 
    "_Comp7WeeklyQuestsController__removeListeners", 
    "_Comp7WeeklyQuestsController__setNewQuestsCallback", 
    "_Comp7WeeklyQuestsController__updateQuests", 
    "fini", 
    "getQuests", 
    "onConnected", 
    "onDisconnected", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__getUpdatedQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onComp7StatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onEventsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onPrbDispatcherCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__setNewQuestsCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__updateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Social Features and Communication

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7WeeklyQuestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7WeeklyQuestsController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7WeeklyQuestsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getTimeToNewQuests", 
    "newQuest", 
    "numBattleQuests", 
    "numBattleQuestsToCompleteByTokenQuestIdx", 
    "numCompletedBattleQuests", 
    "oldQuest", 
    "sortedBattleQuests", 
    "sortedTokenQuests", 
    "timeOfNewQuests"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests.getTimeToNewQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuestsInErrorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller._filterAndAppend

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.comp7_weekly_quests_controller.isWeeklyRewardClaimed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.game_control.comp7_weekly_quests_controller.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- comp7.gui.game_control.comp7_weekly_quests_controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.stop (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.update (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getOffer (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.init (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isSynced (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.start (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType._member_type_ (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.items (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.update (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.init (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests.getTimeToNewQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuestsInErrorState - **INHERITS** -> comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.destroy (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7WeeklyQuestsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7ParsedQuestID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7ParsedQuestID - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7ParsedQuestID._Comp7ParsedQuestID__questIDMatcher (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.EventManager - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.EventManager.hasAnyListener (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.EventManager - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.EventManager.clear (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.EventManager - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.EventManager.register (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getGroups (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.prefetcher (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.questsProgress (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getCompensation (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.isStarted (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.start (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.waitForSync (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.stop (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.init (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.clear (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getRentAction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getEvents (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getActions (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.update (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getItemAction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **INHERITS** -> comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onEventsCacheSyncCompleted (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__updateQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.onDisconnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.onConnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__getUpdatedQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onOffersUpdated (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__setNewQuestsCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onComp7StatusUpdated (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__addListeners (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__removeListeners (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onPrbDispatcherCreated (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.game_control.comp7_weekly_quests_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- comp7.gui.game_control.comp7_weekly_quests_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.Event - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_weekly_quests_controller.Event.clear (Runtime class dictionary)