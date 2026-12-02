# comp7.gui.impl.lobby.battle_results.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.impl.lobby.battle_results.states
- **Objects:** 131
- **Updated:** 2026-12-02 10:58:14

## Objects

### comp7.gui.impl.lobby.battle_results.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/battle_results/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "COMP7_HANGAR_ALIASES", 
    "Comp7FinancialReportTab", 
    "Comp7FinancialReportTabProto", 
    "Comp7LoadingProto", 
    "Comp7LoadingState", 
    "Comp7LoadingStateWithRetainedCamera", 
    "Comp7LoadingWithRetainedCameraProto", 
    "Comp7MissionProgressTab", 
    "Comp7MissionProgressTabProto", 
    "Comp7OverviewTab", 
    "Comp7OverviewTabProto", 
    "Comp7PostBattleResultsEntryProto", 
    "Comp7PostBattleResultsEntryState", 
    "Comp7PostBattleResultsProto", 
    "Comp7PostBattleResultsState", 
    "Comp7TeamScoreTab", 
    "Comp7TeamScoreTabProto", 
    "FinancialReportTabProto", 
    "HijackTransition", 
    "IBattleResultsService", 
    "LoadingProto", 
    "LoadingWithRetainedCameraProto", 
    "MissionProgressTabProto", 
    "OverviewTabProto", 
    "PBSSceneSetup", 
    "PLAYER_TEAM_RESULT", 
    "PostBattleResultsEntryProto", 
    "PostBattleResultsProto", 
    "SubScopeSubLayerState", 
    "SubhangarStateGroupConfig", 
    "SubhangarStateGroups", 
    "TeamScoreTabProto", 
    "TransitionType", 
    "ViewKey", 
    "_COMP7_BONUS_TYPE_RANGE", 
    "_COMP7_PBS_SUBHANGAR_GROUPS_BY_SIZE", 
    "_TANK_SIZE_LOWER_BOUNDS", 
    "_getReusable", 
    "absolute_import", 
    "dependency", 
    "generatePostBattleStateClasses", 
    "getArenaImage", 
    "partial", 
    "registerStates", 
    "registerTransitions", 
    "selectItemByTankSize", 
    "shouldHijackPBSEntry"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.ARENA_BONUS_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.COMP7_HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS", 
    "COMP7_CONFIGURABLE_VEHICLE_PREVIEW", 
    "COMP7_LOBBY_HANGAR", 
    "COMP7_OLS_ENTRY_POINT", 
    "COMP7_PRIME_TIME_ALIAS", 
    "COMP7_STYLE_PREVIEW", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_WCI_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTabProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTabProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.FinancialReportTabProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.LoadingProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions", 
    "resultsState"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState.resultsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions", 
    "resultsState"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera.resultsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7LoadingWithRetainedCameraProto__battleResults", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState", 
    "registerTransitions"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTabProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTabProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.MissionProgressTabProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTabProto"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTabProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.OverviewTabProto"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7PostBattleResultsEntryProto__battleResults", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Comp7PostBattleResultsProto__battleResults", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState", 
    "registerTransitions"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTabProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTabProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.TeamScoreTabProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.FinancialReportTabProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.battle_results.states.BlurredResultTab"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.HijackTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.HijackTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.HijackTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService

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

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.LoadingProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_LoadingProto__battleResults", 
    "_LoadingProto__goToWhenAABBAvailable", 
    "_LoadingProto__hangarSpace", 
    "_LoadingProto__onSpaceAvailable", 
    "_LoadingProto__onSpaceOrVehicleChange", 
    "_getEvents", 
    "_onEntered", 
    "_onExited", 
    "resultsState"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__goToWhenAABBAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceOrVehicleChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.states.LoadingProto._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.states.LoadingProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.LoadingProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.LoadingProto.resultsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_onEntered", 
    "_onExited", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.LoadingProto", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.battle_results.states.MissionProgressTabProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.battle_results.states.BlurredResultTab"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.states.OverviewTabProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_onEntered", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleTab"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.states.OverviewTabProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.OverviewTabProto"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.states.OverviewTabProto.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.OverviewTabProto"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PBSSceneSetup__hangarSpace", 
    "moveCamera", 
    "moveCameraFailed"
  ], 
  "bases": [
    "gui.subhangar.subhangar_state_groups.CameraMover"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraManager, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCameraFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PLAYER_TEAM_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_PostBattleResultsEntryProto__battleResults", 
    "_PostBattleResultsEntryProto__c11nService", 
    "_PostBattleResultsEntryProto__hangarSpace", 
    "_PostBattleResultsEntryProto__itemsCache", 
    "_PostBattleResultsEntryProto__itemsFactory", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "getSubhangarStateGroupConfig", 
    "goTo", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_PostBattleResultsProto__battleResults", 
    "_PostBattleResultsProto__hangarSpace", 
    "_getView", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "_preventNavigationOutside", 
    "getNavigationDescription", 
    "getSubhangarStateGroupConfig", 
    "getViewKey", 
    "prbDispatcher", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider", 
    "gui.battle_results.service.PostBattleResultsStateMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._preventNavigationOutside

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.SubhangarStateGroupConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### comp7.gui.impl.lobby.battle_results.states.SubhangarStateGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "Comp7PostBattleCommon", 
    "Comp7PostBattleDefeat", 
    "Comp7PostBattleLarge", 
    "Comp7PostBattleMedium", 
    "Comp7PostBattleSmall", 
    "Comp7PostBattleVictory", 
    "Customization", 
    "PersonalMissions", 
    "PetDenStorage", 
    "PostBattleCommon", 
    "PostBattleDefeat", 
    "PostBattleLarge", 
    "PostBattleMedium", 
    "PostBattleSmall", 
    "PostBattleVictory", 
    "VehicleHub", 
    "VehicleHubArmorLargeTank", 
    "VehicleHubArmorMediumTank", 
    "VehicleHubArmorSmallTank", 
    "VehicleHubModulesLargeTank", 
    "VehicleHubModulesMediumTank", 
    "VehicleHubModulesSmallTank", 
    "VehicleHubOverviewLargeTank", 
    "VehicleHubOverviewMediumTank", 
    "VehicleHubOverviewSmallTank", 
    "VehicleHubStatsLargeTank", 
    "VehicleHubStatsMediumTank", 
    "VehicleHubStatsSmallTank", 
    "VehicleHubUpgradesLargeTank", 
    "VehicleHubUpgradesMediumTank", 
    "VehicleHubUpgradesSmallTank", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.battle_results.states.SubhangarStateGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.SubhangarStateGroups"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.battle_results.states.TeamScoreTabProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.battle_results.states.BlurredResultTab"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.TransitionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.TransitionType._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.TransitionType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### comp7.gui.impl.lobby.battle_results.states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.states._getReusable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResultsService, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.generatePostBattleStateClasses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.getArenaImage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.partial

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

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lsm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lsm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.states.selectItemByTankSize

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.states.shouldHijackPBSEntry

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera - **INHERITS** -> comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera.resultsState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto - **INHERITS** -> gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.MissionProgressTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.goTo (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.SubhangarStateGroupConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.OverviewTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.TransitionType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.TransitionType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState - **INHERITS** -> comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__goToWhenAABBAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceOrVehicleChange (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.LoadingProto._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.LoadingProto._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.states.LoadingProto.resultsState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.LoadingProto._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState - **INHERITS** -> comp7.gui.impl.lobby.battle_results.states.Comp7LoadingProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState.resultsState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab - **INHERITS** -> comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab.loadingState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab.entryState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState - **INHERITS** -> comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.HijackTransition - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.HijackTransition.execute (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.HijackTransition - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.HijackTransition.getPriority (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getResultsVO (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.requestResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.requestEmblem (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.postResult (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingProto - **INHERITS** -> gui.impl.lobby.battle_results.states.LoadingProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PLAYER_TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup - **INHERITS** -> gui.subhangar.subhangar_state_groups.CameraMover (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCameraFailed (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.TeamScoreTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.OverviewTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleTab (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.OverviewTabProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.OverviewTabProto.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.OverviewTabProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.OverviewTabProto._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab - **INHERITS** -> comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab.loadingState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab.entryState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab - **INHERITS** -> comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab.loadingState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab.entryState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.MissionProgressTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **INHERITS** -> gui.impl.lobby.battle_results.states.LoadingProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.SubhangarStateGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.SubhangarStateGroups - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.SubhangarStateGroups._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.COMP7_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab - **INHERITS** -> comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab.loadingState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab.entryState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.FinancialReportTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.TeamScoreTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **INHERITS** -> gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getView (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._preventNavigationOutside (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getViewLoadCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getViewKey (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.prbDispatcher (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.FinancialReportTabProto (Runtime class __bases__)