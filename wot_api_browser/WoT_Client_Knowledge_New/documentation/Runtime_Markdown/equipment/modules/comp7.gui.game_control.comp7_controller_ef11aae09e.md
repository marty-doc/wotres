# comp7.gui.game_control.comp7_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.game_control.comp7_controller
- **Objects:** 350
- **Updated:** 2026-12-02 10:58:04

## Objects

### comp7.gui.game_control.comp7_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/game_control/comp7_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "BATTLE_CTRL_ID", 
    "COMP7_SCENE", 
    "CacheStatus", 
    "CallbackDelayer", 
    "Comp7Controller", 
    "Comp7LeaderBoard", 
    "Comp7PlayerProgression", 
    "Comp7QualificationState", 
    "Comp7ServerSettings", 
    "Configs", 
    "DisjointSet", 
    "EVENT_BUS_SCOPE", 
    "EntitlementsCache", 
    "Event", 
    "EventManager", 
    "FUNCTIONAL_FLAG", 
    "IBattleSessionProvider", 
    "IComp7Controller", 
    "IEventBoardController", 
    "IGlobalListener", 
    "IHangarLoadingController", 
    "IHangarSpaceSwitchController", 
    "IItemsCache", 
    "LobbyHeaderMenuEvent", 
    "Notifiable", 
    "ONE_SECOND", 
    "PRE_QUEUE_RESTRICTION", 
    "QUEUE_TYPE", 
    "REQ_CRITERIA", 
    "RESTRICTION_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "SEASON_POINTS_ENTITLEMENTS", 
    "SeasonProvider", 
    "SelectDistinctFilter", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "ValidationResult", 
    "Vehicle", 
    "VehicleActionsValidator", 
    "_LeaderboardDataProvider", 
    "_ProgressionDataProvider", 
    "_logger", 
    "absolute_import", 
    "activityPointsEntNameBySeasonNumber", 
    "adisp", 
    "comp7_events", 
    "dependency", 
    "eliteRankEntNameBySeasonNumber", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "g_playerEvents", 
    "getRankById", 
    "getServerUTCTime", 
    "getTimeDeltaFromNow", 
    "isSeasonStatisticsShouldBeShown", 
    "itertools", 
    "logging", 
    "lrange", 
    "maxRankEntNameBySeasonNumber", 
    "namedtuple", 
    "prb_getters", 
    "qualificationTokenBySeasonNumber", 
    "ratingEntNameBySeasonNumber", 
    "time", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.CacheStatus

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

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.CacheStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.CacheStatus"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Comp7LeaderBoard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "EXPECTED_FIELDS_META", 
    "_Comp7LeaderBoard__CUSTOM_EXPECTED_FIELDS_META", 
    "getLastEliteUserPosition", 
    "getLastEliteUserRating", 
    "getRecordsCount", 
    "setData"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.LeaderBoard"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.getLastEliteUserPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7LeaderBoard"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.getLastEliteUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7LeaderBoard"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.getRecordsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7LeaderBoard"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData, leaderboardID, infoType, leaderboardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7LeaderBoard"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Comp7QualificationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMPLETED", 
    "FINALIZING", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "WAITING_BATTLE_RESULTS", 
    "isBattleAllowed", 
    "isCalculationQualificationRating", 
    "isQualificationActive", 
    "isResultsProcessing", 
    "isUnitAllowed", 
    "states"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Comp7QualificationState.isBattleAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7QualificationState"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Comp7QualificationState.isCalculationQualificationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7QualificationState"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Comp7QualificationState.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7QualificationState"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Comp7QualificationState.isResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7QualificationState"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### comp7.gui.game_control.comp7_controller.Comp7QualificationState.isUnitAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7QualificationState"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.IHangarLoadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isHangarLoadedAfterLogin", 
    "onHangarLoadedAfterLogin"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.game_control.comp7_controller.IHangarLoadingController.isHangarLoadedAfterLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.IHangarLoadingController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.game_control.comp7_controller.ONE_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_ALERT_DATA_CLASS", 
    "_PERIOD_INFO_CLASS", 
    "_SeasonProvider__connectionMgr", 
    "_SeasonProvider__getNow", 
    "_SeasonProvider__getSeasonSettings", 
    "_createSeason", 
    "_getAlertBlockData", 
    "_getAllPeripheryIDs", 
    "_getHostList", 
    "_hasPrimeStatusServer", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getMinNonZeroPrimeDelta", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider._ALERT_DATA_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider._PERIOD_INFO_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider._SeasonProvider__getNow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.game_control.comp7_controller.SeasonProvider._createSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleInfo, seasonData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider._getAlertBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider._getAllPeripheryIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider._getHostList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider._hasPrimeStatusServer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getClosestStateChangeTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getEventEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getNextSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getPreviousSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getQuestsTimerLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Timers and Scheduling

### comp7.gui.game_control.comp7_controller.SeasonProvider.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getSeasonsPassed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.game_control.comp7_controller.SeasonProvider.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### comp7.gui.game_control.comp7_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.isInPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.isNotSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SeasonProvider.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.SimpleNotifier"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### comp7.gui.game_control.comp7_controller.TimerNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.game_control.comp7_controller.TimerNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.TimerNotifier"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Timers and Scheduling

### comp7.gui.game_control.comp7_controller.Vehicle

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### comp7.gui.game_control.comp7_controller.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, File System and Packages, User Interface, Resources and Configuration

### comp7.gui.game_control.comp7_controller.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, File System and Packages, User Interface, Resources and Configuration

### comp7.gui.game_control.comp7_controller.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, File System and Packages, User Interface, Resources and Configuration

### comp7.gui.game_control.comp7_controller.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Turrets and Guns

### comp7.gui.game_control.comp7_controller.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, File System and Packages, User Interface, Resources and Configuration

### comp7.gui.game_control.comp7_controller.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.game_control.comp7_controller.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Progression and Economy

### comp7.gui.game_control.comp7_controller.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### comp7.gui.game_control.comp7_controller.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, File System and Packages, User Interface, Resources and Configuration

### comp7.gui.game_control.comp7_controller.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.game_control.comp7_controller.activityPointsEntNameBySeasonNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.eliteRankEntNameBySeasonNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.getRankById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rankId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.game_control.comp7_controller.getTimeDeltaFromNow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- comp7.gui.game_control.comp7_controller.SeasonProvider - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider._PERIOD_INFO_CLASS (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider._createSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getTimer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider._getHostList (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider._ALERT_DATA_CLASS (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller.IHangarLoadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IHangarLoadingController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IHangarLoadingController.isHangarLoadedAfterLogin (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller - **IMPORTS** -> comp7.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller.TimerNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.TimerNotifier - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7QualificationState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7QualificationState - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7QualificationState.isUnitAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7QualificationState - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7QualificationState.isCalculationQualificationRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7QualificationState - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7QualificationState.isQualificationActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7QualificationState - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7QualificationState.isResultsProcessing (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7QualificationState - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7QualificationState.isBattleAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7LeaderBoard - **INHERITS** -> gui.event_boards.event_boards_items.LeaderBoard (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7LeaderBoard - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.getRecordsCount (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7LeaderBoard - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.getLastEliteUserRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7LeaderBoard - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.getLastEliteUserPosition (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7LeaderBoard - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.setData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.typeDescr (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isAutoReturn (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.hasTurrets (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._calcSellPrice (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.roleLabel (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.radio (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isRentPromotion (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.lastCrew (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._getShortInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isGroupReady (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isLocked (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getExtraIconInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.roleActions (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.consumables (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.rentalIsActive (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.searchableShortUserName (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.settings (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.gun (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.initCrew (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isRestoreAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getAnchors (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__createModules (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.clanLock (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.optDevices (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.postProgression (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.installPostProgressionItem (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isPostProgressionExists (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isWheeledTech (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.tags (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._buildCrew (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.searchableUserName (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isSelected (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isPostProgressionActive (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.mayRent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getNewC11nItems (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.hasNationGroup (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.miscAttrs (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.setOutfits (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isEvent (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getOutfitComponent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isPurchased (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isAutoRepair (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.chassis (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isAutoLoadFull (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.typeBigIconResource (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.bonuses (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._compare (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isTelecomRent (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.buyPrices (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isStorageHidden (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.canSell (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.tradeOffPrice (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isWotPlus (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.checkUndamagedState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.turret (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isInBattle (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getGUIEmblemID (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.lock (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isCollectible (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.type (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.engine (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.rotationGroupIdx (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isInUnit (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.iconContour (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getPerfectCrew (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.battleBoosters (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.repairCost (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.canNotBeSold (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.setupLayouts (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getMechanics (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isSeasonRent (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.discountPercentage (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isEarnCrystals (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.hasConsumables (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isAwaitingBattle (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._parserOptDevs (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.roleActionsLabels (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isReadyToFight (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isScout (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isRoleSlotExists (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.restorePrice (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getSimilarCrew (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isFreeXpReserve (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.hasBonusCamo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.typeOfLockingArena (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.rotationGroupNum (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isCrewLocked (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.longUserName (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isXPToTman (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.setCustomState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isAutoEquipFull (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isAmmoEmpty (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.hasStyle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.typeUserName (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.hasBattleTurrets (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.currentSeasonRent (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.clearCustomState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.rentLeftTime (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.mayPurchase (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.hasOutfit (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isFavorite (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.iconSmall (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.hasLockMode (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isObserver (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isRecentlyRestored (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.hasRentPackages (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.unlockedBy (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.canTradeIn (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isExternalRent (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isBroken (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.maxRentDuration (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.crew (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isRented (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isAutoEquip (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isSecret (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.ammoMinSize (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isCrewHidden (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isRestorePossible (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.iconUniqueLight (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.postProgressionAvailability (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.dailyXPFactor (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.rentCompensation (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getUnlocksDescr (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isPremiumIGR (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.name (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isTelecomDealOver (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.level (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.canTradeOff (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.hasOptionalDevices (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getRentPackage (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isPreviewAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isAutoRentStyle (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isPremium (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.hasLimitedRestore (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isFreeExchange (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.groupIDs (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isTelecom (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.rentExpiryTime (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.rentLeftBattles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isUnique (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isTradeInAvailable (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.hasModulesToSelect (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.health (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.setCustomOutfit (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.invID (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.rentalIsOver (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.ammoMaxSize (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.rentLeftWins (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isRentable (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.hasShells (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._getDescriptor (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.createAppliedOutfits (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isFullyElite (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.modules (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.outfits (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getCrewWithSkills (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isDisabledForBuy (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.iconUnique (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.minRentDuration (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isAmmoFull (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getShopIcon (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isAutoLoad (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.xp (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.hasDisclaimer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isInPrebattle (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isCustomStateSet (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.clearPostProgression (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.shells (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isDisabled (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.mayRestore (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isRentAvailable (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isCrewFull (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._mayPurchase (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isAlive (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._parseCompDescr (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.compactDescr (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.battleAbilities (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isElite (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isSpecial (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isUnrecoverable (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isOutfitLocked (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.fuelTank (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.fullDescription (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.rentPackages (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.copyCrew (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getDisclaimerTag (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.crewIndices (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._sortByType (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.hasCrew (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isEquipmentLocked (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getCustomState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.calcCrewBonuses (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.activeInNationGroup (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.modelState (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.role (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isModeHidden (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.minRentPrice (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isRoleSlotActive (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.icon (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.userName (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getOutfit (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.installPostProgression (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.shortUserName (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Vehicle.rentExpiryState (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.getBonusCamo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Vehicle.isRotationApplied (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.SimpleNotifier - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller.CacheStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.CacheStatus - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.CacheStatus._member_type_ (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SelectDistinctFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller - **IMPORTS** -> itertools (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller._ProgressionDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller._ProgressionDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._ProgressionDataProvider._fetchProgression (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._ProgressionDataProvider - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller._ProgressionDataProvider.playerProgression (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller._ProgressionDataProvider - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller._ProgressionDataProvider.lastUpdatedTimestamp (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller._ProgressionDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._ProgressionDataProvider.requestUpdate (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.start (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Configs - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Configs._member_type_ (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller - **IMPORTS** -> adisp (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Notifiable - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Notifiable.startNotification (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Notifiable - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Notifiable.addNotificators (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Notifiable - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Notifiable.clearNotification (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Notifiable - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Notifiable.stopNotification (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Notifiable - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Notifiable.addNotificator (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **INHERITS** -> gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **INHERITS** -> skeletons.gui.game_control.IComp7Controller (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.rating (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.subModes (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.onAccountBecomePlayer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__isRanksConfigAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateGeneralPlayerInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateQualificationBattles (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.init (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateArenaBans (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onQualificationStateChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onEntitlementsChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.bans (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isRandomPrbActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.onDisconnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isElite (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateMainConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__clearEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.progression (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateVehicleCopiesInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onServerSettingsChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateQualificationState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updatePrebattleControls (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onOfflineStatusChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__timerUpdate (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onRestrictionsChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateVehicleBanData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__getActualEntitlements (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onPrbDispatcherCreated (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onEntitlementsCacheUpdated (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.onAvatarBecomePlayer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__getEntitlementCount (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.onConnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onCheckSceneChange (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__applyEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onItemsSyncCompleted (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onQualificationBattlesChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateOfflineStatus (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__timerTick (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__resetTimer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getModeSettings (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__filterEnabledVehiclesCriteria (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onHangarLoadedAfterLogin (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.onAccountBecomeNonPlayer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__roleEquipments (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__comp7Criteria (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateRank (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__getActivityPointsForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__getComp7Stats (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller.LobbyHeaderMenuEvent - **INHERITS** -> gui.shared.events.LobbySimpleEvent (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.CallbackDelayer.destroy (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.NONE (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.SHELL (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.SECRET (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.BADGE (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.ALL (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getCacheTimestamp (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getPlayerEntitlements (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__shouldBeUpdated (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache.update (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__clearCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getCacheEntitlements (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache.getEntitlementCount (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache.reset (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getExpiryTime (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache.clear (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getCacheConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__setStatus (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__isExpired (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getCacheTTL (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IItemsCache.items (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IItemsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IItemsCache.update (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IItemsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IItemsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IItemsCache.init (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IItemsCache - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getRecordsCount (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getTableRecords (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._OwnData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.flushTableRecords (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getLastElitePosition (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__clearCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getLastUpdateTime (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__requestPages (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__loadPageSize (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__getRanges (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__getPagesToLoad (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getOwnData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getMinimumPointsNeeded (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__getRanksConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getLastEliteRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getEliteRankPercent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__invalidateMetaData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.cleanEventsData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.hasEvents (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.joinEvent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.getLeaderboard (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.leaveEvent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.getHangarFlag (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.IEventBoardController.getEvents (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression - **INHERITS** -> gui.event_boards.event_boards_items.IPlayerProgression (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.lastUpdateTime (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.aggregatedDailyData (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7PlayerProgression._Comp7PlayerProgression__getBusinessDate (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.getTop3SeasonVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.todayIndex (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.getVehicleSeasonStats (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7PlayerProgression._isDataStructureValid (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7PlayerProgression._Comp7PlayerProgression__isPrimeHourBefore (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.getSeasonStats (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.allDaysData (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7ServerSettings.comp7Config (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__updateComp7 (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__setInitValues (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__update (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7ServerSettings.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__updateComp7Rewards (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__updateComp7PrestigeRanks (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7ServerSettings.comp7RanksConfig (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__onServerSettingsChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.Comp7ServerSettings.comp7RewardsConfig (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller.VehicleActionsValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.VehicleActionsValidator - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.VehicleActionsValidator.validateVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.VehicleActionsValidator - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.VehicleActionsValidator.validateVehicleBool (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.ValidationResult - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.ValidationResult.restriction (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.ValidationResult - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.ValidationResult._make (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.ValidationResult - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.ValidationResult.isValid (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.ValidationResult - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.ValidationResult.ctx (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.ValidationResult - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.ValidationResult._replace (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.ValidationResult - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.ValidationResult._asdict (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.EventManager - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.EventManager.hasAnyListener (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.EventManager - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EventManager.clear (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EventManager - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.EventManager.register (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- comp7.gui.game_control.comp7_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller - **IMPORTS** -> time (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- comp7.gui.game_control.comp7_controller.DisjointSet - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.DisjointSet - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.DisjointSet.nsubsets (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.DisjointSet - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_controller.DisjointSet.subsets (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.DisjointSet - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.DisjointSet.union (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.DisjointSet.inSameSubset (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.DisjointSet.clear (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.DisjointSet.getSubset (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.DisjointSet.add (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.DisjointSet.getRoot (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_controller.DisjointSet.fromIterables (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)