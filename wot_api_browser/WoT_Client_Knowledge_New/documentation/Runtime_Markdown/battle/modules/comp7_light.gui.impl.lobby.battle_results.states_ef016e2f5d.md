# comp7_light.gui.impl.lobby.battle_results.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.battle_results.states
- **Objects:** 130
- **Updated:** 2026-12-02 10:58:41

## Objects

### comp7_light.gui.impl.lobby.battle_results.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "COMP7_LIGHT_HANGAR_ALIASES", 
    "Comp7LightFinancialReportTab", 
    "Comp7LightFinancialReportTabProto", 
    "Comp7LightLoadingProto", 
    "Comp7LightLoadingState", 
    "Comp7LightLoadingStateWithRetainedCamera", 
    "Comp7LightLoadingWithRetainedCameraProto", 
    "Comp7LightMissionProgressTab", 
    "Comp7LightMissionProgressTabProto", 
    "Comp7LightOverviewTab", 
    "Comp7LightOverviewTabProto", 
    "Comp7LightPostBattleResultsEntryProto", 
    "Comp7LightPostBattleResultsEntryState", 
    "Comp7LightPostBattleResultsProto", 
    "Comp7LightPostBattleResultsState", 
    "Comp7LightTeamScoreTab", 
    "Comp7LightTeamScoreTabProto", 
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
    "_PBS_SUBHANGAR_GROUPS_BY_SIZE", 
    "_TANK_SIZE_LOWER_BOUNDS", 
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

### comp7_light.gui.impl.lobby.battle_results.states.COMP7_LIGHT_HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7_LIGHT_BATTLE_RESULTS", 
    "COMP7_LIGHT_LOBBY_HANGAR", 
    "COMP7_LIGHT_PRIME_TIME_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab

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
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTabProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTabProto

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

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingProto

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

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState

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
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState.resultsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera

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
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera.resultsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab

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
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.MissionProgressTabProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab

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
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTabProto"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTabProto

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

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7LightPostBattleResultsEntryProto__battleResults", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState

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
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Comp7LightPostBattleResultsProto__battleResults", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState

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
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab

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
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTabProto"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTabProto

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

### comp7_light.gui.impl.lobby.battle_results.states.FinancialReportTabProto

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

### comp7_light.gui.impl.lobby.battle_results.states.HijackTransition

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

### comp7_light.gui.impl.lobby.battle_results.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.HijackTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.HijackTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService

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

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto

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

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__goToWhenAABBAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceOrVehicleChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto.resultsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto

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

### comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.states.MissionProgressTabProto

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

### comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto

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

### comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup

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

### comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraManager, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCameraFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.PLAYER_TEAM_RESULT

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

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto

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

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto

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

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._preventNavigationOutside

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState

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

### comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.SubhangarStateGroupConfig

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

### comp7_light.gui.impl.lobby.battle_results.states.SubhangarStateGroups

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

### comp7_light.gui.impl.lobby.battle_results.states.SubhangarStateGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.SubhangarStateGroups"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.states.TeamScoreTabProto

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

### comp7_light.gui.impl.lobby.battle_results.states.TransitionType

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

### comp7_light.gui.impl.lobby.battle_results.states.TransitionType._member_type_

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
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.TransitionType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### comp7_light.gui.impl.lobby.battle_results.states.ViewKey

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

### comp7_light.gui.impl.lobby.battle_results.states.generatePostBattleStateClasses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.getArenaImage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.partial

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

### comp7_light.gui.impl.lobby.battle_results.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lsm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lsm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.states.selectItemByTankSize

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.impl.lobby.battle_results.states.shouldHijackPBSEntry

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab - **INHERITS** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab.loadingState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab.entryState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab - **INHERITS** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab.loadingState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab.entryState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.COMP7_LIGHT_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PLAYER_TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__goToWhenAABBAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceOrVehicleChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._onExited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.states.LoadingProto.resultsState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.SubhangarStateGroupConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.TeamScoreTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleTab (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState - **INHERITS** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto - **INHERITS** -> gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState - **INHERITS** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.serializeParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onExited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.goTo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getResultsVO (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.requestResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.requestEmblem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.postResult (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.MissionProgressTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.FinancialReportTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState - **INHERITS** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState.resultsState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab - **INHERITS** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab.loadingState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab.entryState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.OverviewTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.TransitionType - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.TransitionType._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.SubhangarStateGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.SubhangarStateGroups - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.SubhangarStateGroups._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **INHERITS** -> gui.impl.lobby.battle_results.states.LoadingProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onExited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab - **INHERITS** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab.loadingState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab.entryState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera - **INHERITS** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera.resultsState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.FinancialReportTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingProto - **INHERITS** -> gui.impl.lobby.battle_results.states.LoadingProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.HijackTransition - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.HijackTransition.execute (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.HijackTransition - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.HijackTransition.getPriority (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup - **INHERITS** -> gui.subhangar.subhangar_state_groups.CameraMover (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCamera (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCameraFailed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.MissionProgressTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.TeamScoreTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **INHERITS** -> gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.serializeParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._preventNavigationOutside (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getViewLoadCtx (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getViewKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.prbDispatcher (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onExited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onEntered (Runtime class dictionary)